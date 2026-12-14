import sand3d as s3d

HUB_RADIUS = 30.0
HUB_LENGTH = 60.0
EDGE_FILLET = 1.0
PENTAGON_DIAMETER = 8.0
PENTAGON_THICKNESS = 20.0
NUM_HOLES = 14

hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_LENGTH)
s3d.chamfer(hub, EDGE_FILLET, angle=30)

def pentagonal_cut(angle, z):
    tool = s3d.extrude("Pentagonal cutter", s3d.polygon(5, PENTAGON_DIAMETER), PENTAGON_THICKNESS)
    tool = s3d.at(tool, x=HUB_RADIUS, z=z, rz=angle)
    s3d.cut(hub, tool)

pentagonal_cut(0, 0)
pentagonal_cut(360 / 14, HUB_LENGTH / 13)
pentagonal_cut(2 * 360 / 14, 2 * HUB_LENGTH / 13)
pentagonal_cut(3 * 360 / 14, 3 * HUB_LENGTH / 13)
pentagonal_cut(4 * 360 / 14, 4 * HUB_LENGTH / 13)
pentagonal_cut(5 * 360 / 14, 5 * HUB_LENGTH / 13)
pentagonal_cut(6 * 360 / 14, 6 * HUB_LENGTH / 13)
pentagonal_cut(7 * 360 / 14, 7 * HUB_LENGTH / 13)
pentagonal_cut(8 * 360 / 14, 8 * HUB_LENGTH / 13)
pentagonal_cut(9 * 360 / 14, 9 * HUB_LENGTH / 13)
pentagonal_cut(10 * 360 / 14, 10 * HUB_LENGTH / 13)
pentagonal_cut(11 * 360 / 14, 11 * HUB_LENGTH / 13)
pentagonal_cut(12 * 360 / 14, 12 * HUB_LENGTH / 13)
