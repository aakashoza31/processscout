import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 20.0
THICKNESS = 6.0
WALL = 2.0
RIB_W = 8.0
RIB_H = 4.0
RIB_OFFSET = 30.0
SEC_RIB_W = 4.0
SEC_RIB_H = 2.0
HOLE_D = 4.0
CSK_D = HOLE_D * 1.5
CSK_ANGLE = 90.0
SLOT_W = 5.0
SLOT_L = 12.0
CHAMFER_HORIZ = WALL * math.tan(math.radians(30.0))

outer = s3d.poly([(-LENGTH/2 + CHAMFER_HORIZ, -WIDTH/2), (LENGTH/2 - CHAMFER_HORIZ, -WIDTH/2), (LENGTH/2, -WIDTH/2 + WALL), (LENGTH/2, WIDTH/2 - WALL), (LENGTH/2 - CHAMFER_HORIZ, WIDTH/2), (-LENGTH/2 + CHAMFER_HORIZ, WIDTH/2), (-LENGTH/2, WIDTH/2 - WALL), (-LENGTH/2, -WIDTH/2 + WALL)])
base = s3d.extrude("Base", outer, THICKNESS)
cavity_profile = s3d.poly([(-LENGTH/2 + WALL + CHAMFER_HORIZ, -WIDTH/2 + WALL), (LENGTH/2 - WALL - CHAMFER_HORIZ, -WIDTH/2 + WALL), (LENGTH/2 - WALL, -WIDTH/2 + 2*WALL), (LENGTH/2 - WALL, WIDTH/2 - 2*WALL), (LENGTH/2 - WALL - CHAMFER_HORIZ, WIDTH/2 - WALL), (-LENGTH/2 + WALL + CHAMFER_HORIZ, WIDTH/2 - WALL), (-LENGTH/2 + WALL, WIDTH/2 - 2*WALL), (-LENGTH/2 + WALL, -WIDTH/2 + 2*WALL)])
cavity = s3d.extrude("Cavity", cavity_profile, THICKNESS - 2*WALL, on=s3d.Frame((0, 0, WALL)))
s3d.cut(base, cavity)
central = s3d.at(s3d.box("Central rib", RIB_W, LENGTH, RIB_H), z=THICKNESS)
secondary_y = RIB_OFFSET - WIDTH/2 + SEC_RIB_W/2
secondary = s3d.at(s3d.box("Secondary rib", SEC_RIB_W, LENGTH/2, SEC_RIB_H), y=secondary_y, z=THICKNESS)
s3d.join(base, central, secondary)
s3d.hole(base, HOLE_D, on=[(LENGTH/4, WIDTH/4), (-LENGTH/4, WIDTH/4), (0, -WIDTH/2)], csk=(CSK_D, CSK_ANGLE))
s3d.pocket(base, s3d.rect(SLOT_W, SLOT_L), depth=THICKNESS, on=[s3d.Frame((-LENGTH/2 + SLOT_L/2, 0, THICKNESS)), s3d.Frame((LENGTH/2 - SLOT_L/2, 0, THICKNESS))])