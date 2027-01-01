@echo off
rem Open the theme folders and Edge extensions page.
rem Turn on Developer mode in edge://extensions, then Load unpacked: choose the light or night folder.
start "" "%~dp0"
start "" msedge "edge://extensions"
echo Turn on Developer mode first, then Load unpacked: choose the light or night folder.
pause
