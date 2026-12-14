import sand3d as s3d

LENGTH = 50.0
WIDTH = 31.0
HEIGHT = 19.0
WALL = 2.0
EDGE_RADIUS = 2.0
HOLE_DIAMETER = 3.0
BOSS_RADIUS = 3.0
HOLE_DEPTH = 12.0
CORNER_OFFSET = 5.0
SIDE_HOLE_RADIUS = 4.25
FRONT_OPENING_WIDTH = 10.5
FRONT_OPENING_HEIGHT = 10.5
BRACE_RADIUS_FLOOR = 2.5
BRACE_RADIUS_TOP = 1.0

body = s3d.extrude("enclosure", s3d.rect(LENGTH, WIDTH, r=EDGE_RADIUS), HEIGHT)
cavity = s3d.at(s3d.extrude("cavity tool", s3d.rect(LENGTH-2*WALL, WIDTH-2*WALL), HEIGHT- WALL), z=WALL)
s3d.cut(body, cavity)

boss_frames = s3d.grid(2, 2, LENGTH-2*CORNER_OFFSET, WIDTH-2*CORNER_OFFSET)
bosses = s3d.at(s3d.cylinder("corner bosses", 2*BOSS_RADIUS, HEIGHT-WALL), on=boss_frames, z=WALL)
s3d.join(body, bosses)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=boss_frames.move(z=HEIGHT))

side_frame = s3d.Frame((-LENGTH/2, 0, 9.5), normal=(-1,0,0), up=(0,0,1))
s3d.hole(body, 2*SIDE_HOLE_RADIUS, depth=WALL, on=side_frame)
opening = s3d.at(s3d.box("end opening tool", WALL+2, FRONT_OPENING_WIDTH, FRONT_OPENING_HEIGHT), x=LENGTH/2-WALL/2, z=9.5)
s3d.cut(body, opening)

brace_frames = s3d.grid(2, 2, LENGTH-2*CORNER_OFFSET-2*WALL, WIDTH-2*CORNER_OFFSET-2*WALL)
braces = s3d.at(s3d.cone("internal corner braces", 2*BRACE_RADIUS_FLOOR, HEIGHT-2*WALL, d2=2*BRACE_RADIUS_TOP), on=brace_frames, z=WALL)
s3d.join(body, braces)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=boss_frames.move(z=HEIGHT))
body = s3d.transform(body, x=0, y=0, z=0)