import sand3d as s3d

OUTER_SIDE = 80
COUPLER_LENGTH = 100
WALL_THICKNESS = 2
TAB_WIDTH = 20
TAB_LENGTH = 15
CENTRAL_HOLE_DIAMETER = 30
CHAMFER_DISTANCE = 1

def cross(name, side, tab_width, tab_length, height, z):
    core = s3d.extrude(name, s3d.rect(side, side), height, on=s3d.Frame((0, 0, z)))
    tab = s3d.extrude(name + "Tab", s3d.rect(tab_length, tab_width), height)
    reach = side / 2 + tab_length / 2
    frames = [s3d.Frame((reach, 0, z)), s3d.Frame((-reach, 0, z)), s3d.Frame((0, reach, z)).turn(rz=90), s3d.Frame((0, -reach, z)).turn(rz=90)]
    tabs = s3d.at(tab, on=frames)
    s3d.join(core, tabs)
    return core

outer = cross("Coupler", OUTER_SIDE, TAB_WIDTH, TAB_LENGTH, COUPLER_LENGTH, 0)
cavity = cross("Cavity", OUTER_SIDE - 2 * WALL_THICKNESS, TAB_WIDTH - 2 * WALL_THICKNESS, TAB_LENGTH - WALL_THICKNESS, COUPLER_LENGTH - 2 * WALL_THICKNESS, WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)