import sand3d as s3d
import math
HUB_OUTER_RADIUS = 30
HUB_LENGTH = 40
BORE_RADIUS = 8
FILLET_RADIUS = 2
SLOT_WIDTH = 6
SLOT_HEIGHT = 12
SLOT_OFFSET = 15
FLANGE_THICKNESS = 5
FLANGE_RADIUS = 45
MOUNT_HOLE_RADIUS = 3
MOUNT_HOLE_SPACING = 30
RIB_WIDTH = 4
RIB_HEIGHT = 8
hub = s3d.cylinder("Hub", HUB_OUTER_RADIUS * 2, HUB_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=HUB_LENGTH)
hub = s3d.join(hub, flange)
s3d.hole(hub, BORE_RADIUS * 2)
s3d.chamfer(hub, FILLET_RADIUS, edges="all", angle=30)
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_HEIGHT, HUB_LENGTH / 2), x=HUB_OUTER_RADIUS)
hub = s3d.cut(hub, slot)
s3d.hole(hub, MOUNT_HOLE_RADIUS * 2, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, HUB_LENGTH, RIB_HEIGHT), x=HUB_OUTER_RADIUS)
hub = s3d.join(hub, rib)