
import sys
import cv2

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFileDialog,
    QSlider
)

from PySide6.QtGui import QPixmap, QImage
from PySide6.QtCore import Qt, QTimer


class ColorStudio(QMainWindow):

    def __init__(self):
        super().__init__()

        # Window configuration
        self.setWindowTitle("ColorStudio")
        self.setMinimumSize(900, 600)
        self.resize(1100, 750)

        self.original_pixmap = None

        # Main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Application title
        title = QLabel("COLORSTUDIO")
        title.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
            color: #E7A0C2;
        """)

        subtitle = QLabel("Your personal video recoloring studio")
        subtitle.setStyleSheet("color: #AAAAAA;")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Video preview
        self.preview = QLabel("Import a video to get started")
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setStyleSheet("""
            background-color: #181818;
            color: #888888;
            border: 1px solid #444444;
            border-radius: 10px;
            font-size: 16px;
        """)

        main_layout.addWidget(self.preview, stretch=1)

        # Import button
        button_layout = QHBoxLayout()

        import_button = QPushButton("Import Video")
        import_button.clicked.connect(self.import_video)

        import_button.setStyleSheet("""
            QPushButton {
                background-color: #C76B99;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #DF86B0;
            }
        """)

        button_layout.addWidget(import_button)
        button_layout.addStretch()

        main_layout.addLayout(button_layout)

        # Status bar
        self.statusBar().showMessage("Ready")

        #Playback controls
        self.video = None
        self.video_fps = 30
        self.total_frames = 0
        self.current_frame = 0
        self.is_playing = False

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_frame)

        # Playback controls
        playback_layout = QHBoxLayout()

        #Play button
        self.play_button = QPushButton("Play")
        self.play_button.clicked.connect(self.play_video)

        # Pause button
        self.pause_button = QPushButton("Pause")
        self.pause_button.clicked.connect(self.pause_video)

        # Timeline slider
        self.timeline = QSlider(Qt.Orientation.Horizontal)
        self.timeline.setMinimum(0)
        self.timeline.setMaximum(0)
        self.timeline.sliderMoved.connect(self.seek_video)

        # Time display
        self.time_label = QLabel("00:00 / 00:00")

        playback_layout.addWidget(self.play_button)
        playback_layout.addWidget(self.pause_button)
        playback_layout.addWidget(self.timeline, stretch=1)
        playback_layout.addWidget(self.time_label)

        main_layout.addLayout(playback_layout)


    def import_video(self):

        # Stop any existing playback
        self.timer.stop()
        self.is_playing = False

        # Release previously imported video
        if self.video is not None:
            self.video.release()

        # Open file selection dialog
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select a Video",
            "",
            "Video Files (*.mp4 *.mov *.avi *.mkv)"
        )

        if not file_path:
            return

        # Open video
        self.video = cv2.VideoCapture(file_path)

        if not self.video.isOpened():
            self.statusBar().showMessage("Could not open video.")
            self.video.release()
            self.video = None
            return

        # Get video information
        self.video_fps = self.video.get(cv2.CAP_PROP_FPS)
        self.total_frames = int(
            self.video.get(cv2.CAP_PROP_FRAME_COUNT)
        )

        # Fallback in case FPS information is unavailable
        if self.video_fps <= 0:
            self.video_fps = 30

        self.current_frame = 0

        # Configure timeline
        self.timeline.setRange(0, max(0, self.total_frames - 1))
        self.timeline.setValue(0)

        # Extract first frame
        success, frame = self.video.read()

        if success:

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            height, width, channels = frame.shape
            bytes_per_line = channels * width

            image = QImage(
                frame.data,
                width,
                height,
                bytes_per_line,
                QImage.Format.Format_RGB888
            ).copy()

            self.original_pixmap = QPixmap.fromImage(image)
            self.display_frame()

            filename = file_path.split("/")[-1].split("\\")[-1]

            self.statusBar().showMessage(
                f"Loaded: {filename} | Resolution: {width} x {height}"
            )

        else:
            self.statusBar().showMessage(
                "Could not extract video frame."
            )
            self.video.release()
            self.video = None

    def play_video(self):

        if self.video is None:
            return

        if self.current_frame >= self.total_frames - 1:
            self.seek_video(0)

        self.is_playing = True

        interval = int(1000 / self.video_fps)

        self.timer.start(interval)


    def pause_video(self):

        self.timer.stop()
        self.is_playing = False

    
    def display_frame(self):

        if self.original_pixmap:

            scaled_pixmap = self.original_pixmap.scaled(
                self.preview.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            self.preview.setPixmap(scaled_pixmap)


    def resizeEvent(self, event):

        super().resizeEvent(event)
        self.display_frame()

    def next_frame(self):

        # Make sure a video is loaded
        if self.video is None:
            return

        # Read the next frame
        success, frame = self.video.read()

        # Check if a frame was successfully retrieved
        if not success:
            self.pause_video()
            return

        # Convert frame from BGR to RGB
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Get frame dimensions
        height, width, channels = frame.shape
        bytes_per_line = channels * width

        # Convert frame into a Qt image
        image = QImage(
            frame.data,
            width,
            height,
            bytes_per_line,
            QImage.Format.Format_RGB888
        ).copy()

        # Display the frame
        self.original_pixmap = QPixmap.fromImage(image)
        self.display_frame()

        # Update playback position
        self.current_frame = int(
            self.video.get(cv2.CAP_PROP_POS_FRAMES)
        )

        # Update timeline without triggering seek_video()
        self.timeline.blockSignals(True)
        self.timeline.setValue(self.current_frame)
        self.timeline.blockSignals(False)

    def seek_video(self, frame_number):

        if self.video is None:
            return

        self.video.set(
            cv2.CAP_PROP_POS_FRAMES,
            frame_number
        )

        success, frame = self.video.read()

        if not success:
            return

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        height, width, channels = frame.shape
        bytes_per_line = channels * width

        image = QImage(
            frame.data,
            width,
            height,
            bytes_per_line,
            QImage.Format.Format_RGB888
        ).copy()

        self.original_pixmap = QPixmap.fromImage(image)
        self.display_frame()

        #update playback position after reading frame
        self.current_frame = int(
            self.video.get(cv2.CAP_PROP_POS_FRAMES)
        )


# Launch application
if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = ColorStudio()
    window.show()

    sys.exit(app.exec())
