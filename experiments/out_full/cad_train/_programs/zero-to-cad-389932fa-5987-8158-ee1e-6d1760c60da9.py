import sand3d as s3d
import math

L = 80.0
W = 30.0
H = 30.0
WALL_T = 2.0
CHAMFER = 0.5
HOLE_D = 4.0
RELIEF_W = 4.0
RELIEF_H = 4.0
RELIEF_D = 3.0
RIB_T = 1.0
RIB_H = 5.0
RIB_SPACING = 10.0
RIB_DEPTH = 4.0

outer = s3d.extrude("Enclosure", s3d.rect(L, W, chamfer=CHAMFER), H)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(L - 2 * WALL_T, W - 2 * WALL_T, chamfer=CHAMFER), H - 2 * WALL_T), z=WALL_T)
s3d.cut(outer, cavity)
relief_y = -(W - 2 * WALL_T) / 2 + WALL_T
relief_z = H / 2 + (-(H - 2 * WALL_T) / 2 + WALL_T)
relief = s3d.at(s3d.box("Relief", RELIEF_D + WALL_T, RELIEF_W, RELIEF_H), x=-L / 2 + RELIEF_D / 2, y=relief_y, z=relief_z - RELIEF_H / 2, ry=90)
s3d.cut(outer, relief)
s3d.hole(outer, HOLE_D, on=[(-L / 4, 0), (L / 4, 0)])
rib_count = int((W - 2 * WALL_T) / RIB_SPACING)
ribs = s3d.at(s3d.box("Rib cutter", RIB_T, RIB_H, RIB_DEPTH + WALL_T), on=s3d.grid(rib_count, 1, RIB_SPACING), z=0)
s3d.cut(outer, ribs)
