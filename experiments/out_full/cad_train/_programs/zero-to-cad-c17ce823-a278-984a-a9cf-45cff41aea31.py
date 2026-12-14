import sand3d as s3d

TROUGH_LENGTH = 80.0
TROUGH_WIDTH = 50.0
TROUGH_HEIGHT = 30.0
WALL_THICKNESS = 2.0
V_GROOVE_DEPTH = 8.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 6.0
BOSS_OFFSET_FROM_WALL = 5.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
NUM_HOLES = 2

v_half_width = (TROUGH_WIDTH - 2 * WALL_THICKNESS) / 2
profile = s3d.poly([(-TROUGH_WIDTH / 2, 0), (TROUGH_WIDTH / 2, 0), (TROUGH_WIDTH / 2, TROUGH_HEIGHT), (v_half_width, TROUGH_HEIGHT), (0, TROUGH_HEIGHT - V_GROOVE_DEPTH), (-v_half_width, TROUGH_HEIGHT), (-TROUGH_WIDTH / 2, TROUGH_HEIGHT)])
frame = s3d.Frame((-TROUGH_LENGTH / 2 + 1.5, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
trough = s3d.extrude("Trough", profile, TROUGH_LENGTH, on=frame)
boss_y = -TROUGH_WIDTH / 2 + WALL_THICKNESS + BOSS_OFFSET_FROM_WALL
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=WALL_THICKNESS - TROUGH_LENGTH / 2 + 1.5, y=boss_y)
trough = s3d.join(trough, boss)
holes = s3d.grid(NUM_HOLES, 1, HOLE_SPACING, 0).move(x=1.5, z=TROUGH_HEIGHT / 2).turn(rx=90)
s3d.hole(trough, HOLE_DIAMETER, on=holes)
s3d.chamfer(trough, CHAMFER_DISTANCE, edges="side")