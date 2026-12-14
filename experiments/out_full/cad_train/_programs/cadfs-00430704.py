import sand3d as s3d

WIDTH = 76.2
LENGTH = 152.4
HEIGHT = 50.8
WALL = 2.54
HOLE_RADIUS = 2.5527
PITCH = 25.4
HOLE_COLUMNS = 3
HOLE_ROWS = 6

body = s3d.box("Perforated rectangular tube", WIDTH, LENGTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", WIDTH - 2 * WALL, LENGTH + 2 * WALL, HEIGHT - 2 * WALL), z=WALL)
s3d.cut(body, cavity)

broad_frames = s3d.grid(HOLE_COLUMNS, HOLE_ROWS, PITCH, PITCH)
s3d.hole(body, 2 * HOLE_RADIUS, on=broad_frames)

side_plane = s3d.Frame((WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
side_frames = s3d.grid(HOLE_ROWS, 2, PITCH, PITCH, on=side_plane)
s3d.hole(body, 2 * HOLE_RADIUS, on=side_frames)
