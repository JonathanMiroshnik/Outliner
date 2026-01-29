# Outliner
Creates a customizable outline around a figure in an image using rembg

To use this repository, you must do two things:
1. pip install -r requirements.txt
2. pip install "rembg[cpu]" **OR** pip install "rembg[gpu]" - depending on what you want.

There are 2 relevant files:
remove_bg.py - Removes the background of an image and saves the result.
create_outline.py - The main file of this repository. You may use a --help flag to understand the options better.

`create_outline.py --help`:
usage: create_outline.py [-h] [-i INPUT] [-b BG_REMOVED] [-o OUTPUT] [-e EXPANSION] [-t THICKNESS] [-c COLOR]
                         [--shape {line,marker}] [--shape-type {circle,square,triangle,diamond,star,cross}]
                         [--shape-spacing SHAPE_SPACING] [--shape-size SHAPE_SIZE] [--marker-color MARKER_COLOR]
                         [--include-border] [--border-margin BORDER_MARGIN]

Create outline overlay from images with optional automatic background removal

options:
  -h, --help            show this help message and exit
  -i INPUT, --input INPUT
                        Input original image (default: here2.jpg)
  -b BG_REMOVED, --bg-removed BG_REMOVED
                        Optional: Background-removed image. If not provided, background will be removed automatically.
  -o OUTPUT, --output OUTPUT
                        Output image path (default: auto-generated)
  -e EXPANSION, --expansion EXPANSION
                        Pixels to expand mask (default: 5)
  -t THICKNESS, --thickness THICKNESS
                        Outline thickness for solid lines (default: 2)
  -c COLOR, --color COLOR
                        Outline color as BGR values (default: 0,255,0 = green)
  --shape {line,marker}
                        Outline shape: 'line' for solid line, 'marker' for shapes (default: line)
  --shape-type {circle,square,triangle,diamond,star,cross}
                        Type of marker (default: circle)
  --shape-spacing SHAPE_SPACING
                        Distance between shapes in pixels (default: 10)
  --shape-size SHAPE_SIZE
                        Size of shapes in pixels (default: 3)
  --marker-color MARKER_COLOR
                        BGR color for markers (e.g., '255,0,0' for red). If not set, uses --color
  --include-border      Include outline near image borders (default: exclude)
  --border-margin BORDER_MARGIN
                        Distance from border to exclude (in pixels, default: 5)

Examples:
  Basic usage with automatic background removal (green solid line):
    create_outline.py -i here2.jpg
  
  Use pre-existing background-removed image:
    create_outline.py -i here2.jpg -b here2_nobg.png
  
  Custom solid line with different color and thickness:
    create_outline.py -i input.jpg -e 10 -t 3 -c "255,0,0"
  
  Circle markers along the outline:
    create_outline.py -i input.jpg --shape marker --shape-type circle --shape-size 5 --shape-spacing 15
  
  Square markers with custom color:
    create_outline.py -i input.jpg --shape marker --shape-type square --shape-size 4 --shape-spacing 12 --marker-color "0,0,255"
  
  Triangle markers with border exclusion:
    create_outline.py -i input.jpg --shape marker --shape-type triangle --shape-size 6 --shape-spacing 20 --border-margin 10
  
  Diamond markers with large expansion:
    create_outline.py -i input.jpg --shape marker --shape-type diamond -e 15 --shape-size 8 --shape-spacing 25
  
  Star markers with different colors for outline and markers:
    create_outline.py -i input.jpg --shape marker --shape-type star -c "0,255,0" --marker-color "255,0,255" --shape-size 7 --shape-spacing 18
  
  Cross markers with thick lines:
    create_outline.py -i input.jpg --shape marker --shape-type cross --shape-size 5 --shape-spacing 15 -t 2
  
  Include border outlines (default is to exclude):
    create_outline.py -i input.jpg --include-border -e 8 -t 2
  
  Custom output filename:
    create_outline.py -i input.jpg -o custom_output.png -e 5 -t 2
  
  Multiple options combined:
    create_outline.py -i input.jpg --shape marker --shape-type circle --shape-size 4 --shape-spacing 12 -e 8 --border-margin 8 -c "255,128,0"