import sand3d as s3d

COVER_WIDTH = 80.0
COVER_DEPTH = 60.0
COVER_HEIGHT = 15.0
SHOULDER_RADIUS = 3.0
WALL_THICKNESS = 4.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 30.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SETBACK = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 60.0
RIB_DEPTH = 5.0
RIB_FILLET = 0.8

cover = s3d.box("Cover assembly", COVER_WIDTH, COVER_DEPTH, COVER_HEIGHT)
s3d.fillet(cover, SHOULDER_RADIUS, edges="side")
s3d.chamfer(cover, CHAMFER_SIZE, edges="top")
s3d.pocket(cover, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=COVER_HEIGHT + WALL_THICKNESS, on=s3d.grid(1, 2, 0, SLOT_SPACING).move(z=COVER_HEIGHT))
s3d.hole(cover, HOLE_DIAMETER, on=s3d.grid(2, 2, COVER_WIDTH - 2 * HOLE_SETBACK, COVER_DEPTH - 2 * HOLE_SETBACK).move(z=COVER_HEIGHT))
rib = s3d.box("Raised rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
s3d.fillet(rib, RIB_FILLET, edges="top")
rib = s3d.at(rib, z=COVER_HEIGHT)
s3d.join(cover, rib)