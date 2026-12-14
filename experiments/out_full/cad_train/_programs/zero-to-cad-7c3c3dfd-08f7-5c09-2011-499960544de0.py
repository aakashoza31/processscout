import sand3d as s3d

OUTER_RADIUS = 20
INNER_RADIUS = 15
BELLOWS_LENGTH = 80
INLET_RADIUS = 8
CORRUGATION_AMP = 2
CORRUGATION_HEIGHT = 4
CORRUGATION_SPACING = 2
SLOT_DEPTH = 6
SLOT_WIDTH = 4
SLOT_HEIGHT = 6
SLOT_SPACING_Z = 10
NUM_SLOTS_THETA = 6
CHAMFER_SIZE = 0.5

root_profile = [(INNER_RADIUS, 0), (OUTER_RADIUS, 0)]
first_ridges = [(OUTER_RADIUS + CORRUGATION_AMP, 2), (OUTER_RADIUS, 4), (22, 8), (20, 10), (22, 14), (20, 16), (22, 20), (20, 22)]
second_ridges = [(22, 26), (20, 28), (22, 32), (20, 34), (22, 38), (20, 40), (22, 44), (20, 46)]
third_ridges = [(22, 50), (20, 52), (22, 56), (20, 58), (22, 62), (20, 64), (22, 68), (20, 70)]
profile = root_profile + first_ridges + second_ridges + third_ridges + [(INNER_RADIUS, BELLOWS_LENGTH - INLET_RADIUS)]
bellows = s3d.revolve("Bellows", profile)

def slot_row(z):
    tool = s3d.box("SlotCutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT)
    tools = s3d.at(tool, on=s3d.ring(NUM_SLOTS_THETA, INNER_RADIUS + (OUTER_RADIUS - INNER_RADIUS) / 2).move(z=z))
    s3d.cut(bellows, tools)

slot_row(INLET_RADIUS)
slot_row(INLET_RADIUS + SLOT_SPACING_Z)
slot_row(INLET_RADIUS + 2 * SLOT_SPACING_Z)
slot_row(INLET_RADIUS + 3 * SLOT_SPACING_Z)
slot_row(INLET_RADIUS + 4 * SLOT_SPACING_Z)
slot_row(INLET_RADIUS + 5 * SLOT_SPACING_Z)
slot_row(INLET_RADIUS + 6 * SLOT_SPACING_Z)
s3d.chamfer(bellows, CHAMFER_SIZE, angle=1)