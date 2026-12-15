# 🎨 ColorStudio

**A Python-based desktop application for video object recoloring.**

ColorStudio is a personal software development project focused on making video recoloring more accessible. The goal is to allow users to select objects in a video, change their colors, and preserve the natural appearance of the original footage.

The application is being developed with Python, combining computer vision and a graphical user interface to create an intuitive video editing experience.

## ✨ Features

### Currently Implemented
- 📂 Import MP4 video files.
- 🎬 Preview imported videos.
- ▶️ Play and pause video playback.
- ⏩ Navigate through videos using a timeline slider.
- 🖥️ Desktop interface built with PySide6.

### Planned Features
- 🎯 AI-powered object selection.
- 🖌️ Manual selection with brush and eraser tools.
- 🎨 Recolor selected objects.
- 🌈 Preserve original lighting, shadows, highlights, and textures.
- 🔄 Track selected objects across video frames.
- 📤 Export edited videos.

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PySide6 | Desktop graphical user interface |
| OpenCV | Video processing and frame manipulation |
| NumPy | Image and pixel operations |
| SAM 2 | Planned AI object segmentation |
| FFmpeg | Planned video encoding and export |

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Git

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/ColorStudio.git
   ```

2. Navigate to the project directory:

   ```bash
   cd ColorStudio
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Launch the application:

   ```bash
   python main.py
   ```

## 📁 Project Structure

```text
ColorStudio/
│
├── assets/              # Application assets
├── exports/             # Exported videos
├── main.py              # Main application and GUI
├── video_processor.py   # Video processing functionality
├── color_editor.py      # Color manipulation functionality
├── object_selector.py   # Object selection functionality
├── requirements.txt     # Project dependencies
├── README.md
└── .gitignore
```

## 🎯 Project Goals

The main objective of ColorStudio is to develop a video editing tool that combines object segmentation with natural-looking color manipulation.

Rather than simply replacing pixels with a new color, the long-term goal is to preserve the original video's visual details, including lighting, shadows, highlights, and texture.

Inspiration behind this: As an editor I needed an application that allowed such changes effortless and most of all for free!

## 📌 Development Status

<sub>Currently in active development.</sub>

ColorStudio is a work in progress. Features will be implemented incrementally as the application evolves.

## 👩‍
