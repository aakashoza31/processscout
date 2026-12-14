import sand3d as s3d
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
HUB_DIAMETER = 20.0
THICKNESS = 8.0
CLEARANCE_BORE_DIAMETER = 10.0
EDGE_ROUND_RADIUS = 1.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 4.0
MOUNT_HOLE_DIAMETER = 4.0
half_length = ARM_LENGTH + HUB_DIAMETER / 2.0
profile = s3d.poly([(-ARM_WIDTH/2, -half_length), (ARM_WIDTH/2, -half_length), (ARM_WIDTH/2, -HUB_DIAMETER/2), (half_length, -HUB_DIAMETER/2), (half_length, HUB_DIAMETER/2), (ARM_WIDTH/2, HUB_DIAMETER/2), (ARM_WIDTH/2, half_length), (-ARM_WIDTH/2, half_length), (-ARM_WIDTH/2, HUB_DIAMETER/2), (-half_length, HUB_DIAMETER/2), (-half_length, -HUB_DIAMETER/2), (-ARM_WIDTH/2, -HUB_DIAMETER/2)])
cross = s3d.extrude("Cross", profile, THICKNESS)
s3d.fillet(cross, EDGE_ROUND_RADIUS, edges="top")
s3d.hole(cross, CLEARANCE_BORE_DIAMETER)
rib_length = ARM_LENGTH - RIB_OFFSET
rib_center_y = ARM_LENGTH / 2.0 - RIB_OFFSET / 2.0
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), y=rib_center_y)
s3d.join(cross, rib)
hole_distance = ARM_LENGTH + HUB_DIAMETER / 2.0
s3d.hole(cross, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, hole_distance, start=0))