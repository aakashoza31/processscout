import sand3d as s3d
import math

OUTER_RADIUS_TOP = 40
OUTER_RADIUS_BOTTOM = 30
HEIGHT = 60
WALL_THICKNESS = 3
MOUNT_HOLE_DIAMETER = 10
MOUNT_HOLE_OFFSET = 15
FILLET_RADIUS = 2
RIB_WIDTH = 8
RIB_HEIGHT = 20
RIB_THICKNESS = 3
SLOT_WIDTH = 6
SLOT_HEIGHT = 15
SLOT_DEPTH = 4
SLOT_OFFSET_Y = 20

slope = (OUTER_RADIUS_TOP - OUTER_RADIUS_BOTTOM) / HEIGHT
wall_radial_offset = WALL_THICKNESS * math.sqrt(1 + slope * slope)
inner_bottom_z = WALL_THICKNESS
inner_top_z = HEIGHT - WALL_THICKNESS
inner_radius_bottom = OUTER_RADIUS_TOP - slope * inner_bottom_z - wall_radial_offset
inner_radius_top = OUTER_RADIUS_TOP - slope * inner_top_z - wall_radial_offset

body = s3d.extrude("Tapered shell", s3d.circle(2 * OUTER_RADIUS_TOP), HEIGHT, taper=math.degrees(math.atan(slope)))
cavity = s3d.at(s3d.extrude("Internal cavity", s3d.circle(2 * inner_radius_bottom), inner_top_z - inner_bottom_z, taper=math.degrees(math.atan((inner_radius_bottom - inner_radius_top) / (inner_top_z - inner_bottom_z)))), z=inner_bottom_z)
s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=(MOUNT_HOLE_OFFSET, 0), depth=HEIGHT + 2 * WALL_THICKNESS)
slot = s3d.at(s3d.box("Top slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH), y=SLOT_OFFSET_Y, z=HEIGHT - SLOT_DEPTH)
s3d.cut(body, slot)
rib = s3d.at(s3d.box("Raised rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=HEIGHT)
s3d.join(body, rib)
s3d.fillet(body, FILLET_RADIUS, edges="top")