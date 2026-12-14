import sand3d as s3d

LENGTH = 203.2
WIDTH = 25.4
HEIGHT = 25.4
WALL = 1.6002
HOLE_DIAMETER = 5.1054
HOLE_PITCH = 25.4
HOLE_COUNT = 8

part = s3d.box("part", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", LENGTH + 2 * WALL, WIDTH - 2 * WALL, HEIGHT - 2 * WALL), z=WALL)
s3d.cut(part, cavity)
# Top and side openings are repeated on frames along the long axis.
top_holes = s3d.ring(HOLE_COUNT, HOLE_PITCH, angle=0).move(x=-LENGTH / 2 + 12.7)
s3d.hole(part, HOLE_DIAMETER, on=top_holes)
side_frames = s3d.grid(HOLE_COUNT, 1, HOLE_PITCH).move(x=-LENGTH / 2 + 12.7)
side_frames = [frame.turn(rx=90) for frame in side_frames]
s3d.hole(part, HOLE_DIAMETER, on=side_frames)