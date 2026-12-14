import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
BLOCK_THICKNESS = 12.0
BLOCK_HEIGHT = 15.0
RIB_WIDTH = 15.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 6.0
RIB_CENTER_Y = 5.0
outer_radius = OUTER_DIAMETER / 2
chord_length = 2 * math.sqrt(outer_radius**2 - (outer_radius - BLOCK_HEIGHT)**2)
p1 = (-chord_length / 2, 0)
p2 = (outer_radius, BLOCK_HEIGHT)
p3 = (chord_length / 2, 0)
base_profile = s3d.poly([p1, s3d.arc(through=p2, to=p3)])
base = s3d.extrude("Base", base_profile, BLOCK_THICKNESS)
rib = s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.at(rib, y=RIB_CENTER_Y, z=BLOCK_THICKNESS)
s3d.join(base, rib)