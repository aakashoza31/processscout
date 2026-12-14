import sand3d as s3d
import math

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 8.0
WEB_RADIUS = 12.0
HOLE_DIAMETER = 10.0
FILLET_RADIUS = 4.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 6.0
RIB_OFFSET = 15.0
RIB_DEPTH = THICKNESS

arc_radius = WEB_RADIUS / math.sqrt(2)
arc_center_x = WIDTH / 2 - WEB_RADIUS / 2
arc_center_y = HEIGHT / 2 - WEB_RADIUS / 2
outline_shift = arc_radius - WEB_RADIUS / 2
plate = s3d.extrude("Plate", s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, HEIGHT / 2 - WEB_RADIUS), s3d.arc(center=(arc_center_x, arc_center_y), r=arc_radius, start=-45, end=135), (WIDTH / 2 - WEB_RADIUS, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)]), THICKNESS)
s3d.transform(plate, x=outline_shift, y=outline_shift)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, HOLE_DIAMETER)
pocket_x = -WIDTH / 2 + RIB_OFFSET + RIB_THICKNESS / 2 + outline_shift
s3d.pocket(plate, s3d.rect(RIB_THICKNESS, RIB_HEIGHT), depth=RIB_DEPTH, on=plate.face("top").move(x=pocket_x))