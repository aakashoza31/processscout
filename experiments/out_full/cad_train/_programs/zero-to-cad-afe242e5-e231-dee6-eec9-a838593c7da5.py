import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 10.0
RIB_INNER_THICKNESS = 3.0
RIB_OUTER_THICKNESS = 6.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING_X = 50.0
MOUNT_HOLE_SPACING_Y = 40.0
CHAMFER_SIZE = 0.8
CABLE_POCKET_WIDTH = 30.0
CABLE_POCKET_DEPTH = 15.0
CABLE_POCKET_THICKNESS = 2.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 8.0

rib_bottom_length = PLATE_LENGTH + 2 * RIB_INNER_THICKNESS
rib_bottom_width = PLATE_WIDTH + 2 * RIB_INNER_THICKNESS
rib_top_length = PLATE_LENGTH + 2 * (RIB_INNER_THICKNESS + RIB_OUTER_THICKNESS)
rib_top_width = PLATE_WIDTH + 2 * (RIB_INNER_THICKNESS + RIB_OUTER_THICKNESS)
rib_taper = -math.degrees(math.atan((rib_top_length - rib_bottom_length) / (2 * (RIB_HEIGHT - PLATE_THICKNESS / 5))))
rib = s3d.extrude("peripheral rib", s3d.rect(rib_bottom_length, rib_bottom_width), RIB_HEIGHT, taper=rib_taper, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.join(plate, rib)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
pocket = s3d.box("cable pocket tool", CABLE_POCKET_WIDTH, CABLE_POCKET_DEPTH, CABLE_POCKET_THICKNESS)
pocket = s3d.at(pocket, x=PLATE_LENGTH / 2 + RIB_INNER_THICKNESS + RIB_OUTER_THICKNESS / 2, z=PLATE_THICKNESS + RIB_HEIGHT - CABLE_POCKET_THICKNESS / 2)
s3d.cut(plate, pocket)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=60)