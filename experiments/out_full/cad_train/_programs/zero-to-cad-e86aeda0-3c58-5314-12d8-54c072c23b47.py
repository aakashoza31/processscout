import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_RADIUS_ROOT = 20.0
ARM_RADIUS_TIP = 8.0
PIVOT_RADIUS = 25.0
PIVOT_THICKNESS = 6.0
PIVOT_FILLET_RADIUS = 2.0
BOSS_DIAMETER = 22.0
BOSS_LENGTH = 12.0
HEX_SOCKET_SIDE = 10.0
HEX_SOCKET_DEPTH = 8.0
LATTICE_SPACING = 12.0
LATTICE_HOLE_DIA = 3.0
WALL_THICKNESS = 2.0

flange = s3d.cylinder("flange", PIVOT_RADIUS * 2, PIVOT_THICKNESS)
s3d.fillet(flange, PIVOT_FILLET_RADIUS, edges="top")
arm = s3d.cone("arm", ARM_RADIUS_ROOT * 2, ARM_LENGTH, d2=ARM_RADIUS_TIP * 2)
s3d.join(flange, arm)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_LENGTH), z=ARM_LENGTH)
s3d.join(flange, boss)
socket = s3d.at(s3d.extrude("hex socket", s3d.polygon(6, HEX_SOCKET_SIDE), HEX_SOCKET_DEPTH), z=ARM_LENGTH + BOSS_LENGTH - HEX_SOCKET_DEPTH)
s3d.cut(flange, socket)
s3d.hole(flange, LATTICE_HOLE_DIA, on=s3d.grid(3, 1, LATTICE_SPACING).move(y=-7.608), depth=ARM_LENGTH + 2 * WALL_THICKNESS)
s3d.hole(flange, LATTICE_HOLE_DIA, on=s3d.grid(2, 1, LATTICE_SPACING).move(y=2.784), depth=ARM_LENGTH + 2 * WALL_THICKNESS)
s3d.hole(flange, LATTICE_HOLE_DIA, on=s3d.grid(3, 1, LATTICE_SPACING).move(y=13.176), depth=ARM_LENGTH + 2 * WALL_THICKNESS)
s3d.material(flange, "steel")