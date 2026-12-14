import sand3d as s3d

JAW_LENGTH = 70.0
JAW_WIDTH = 30.0
JAW_HEIGHT = 15.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = WALL_THICKNESS + 0.5
SLOT_LENGTH_FACTOR = 0.7
TAP_HOLE_DIAMETER = 4.5
CHAMFER_SIZE = 0.8
RIB_THICKNESS = 3.0
RIB_SPACING = 10.0

slot_length = JAW_LENGTH * SLOT_LENGTH_FACTOR
cavity_width = JAW_WIDTH - 2 * WALL_THICKNESS
cavity_height = JAW_HEIGHT - 2 * WALL_THICKNESS
cavity_length = JAW_LENGTH - 2 * WALL_THICKNESS
rib_height = JAW_HEIGHT - 2 * WALL_THICKNESS
rib_count = int((JAW_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING)
base = s3d.box("Jaw", JAW_WIDTH, JAW_HEIGHT, JAW_LENGTH)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
s3d.cut(base,
    s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_DEPTH + WALL_THICKNESS, slot_length), y=JAW_HEIGHT/2, z=(JAW_LENGTH-slot_length)/2),
    s3d.at(s3d.box("Cavity", cavity_width, cavity_height, cavity_length), z=WALL_THICKNESS),
    s3d.at(s3d.cylinder("Tap hole tool", TAP_HOLE_DIAMETER, JAW_HEIGHT-2*WALL_THICKNESS+WALL_THICKNESS), y=JAW_HEIGHT/2-WALL_THICKNESS-2.0, z=JAW_LENGTH-(JAW_HEIGHT-2*WALL_THICKNESS)/2))
ribs = s3d.at(s3d.box("Rib recess", RIB_THICKNESS, WALL_THICKNESS*2, rib_height), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-3, y=-JAW_HEIGHT/2))
s3d.cut(base, ribs)
