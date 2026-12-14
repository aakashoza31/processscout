import sand3d as s3d
import math
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CHAMFER_DIST = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_OFFSET = 8.0
SENSOR_HOLE_DIAMETER = 4.0
SENSOR_HOLE_SPACING = 12.0
SENSOR_ROWS = 4
SENSOR_COLS = 5
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
plate = s3d.box("Base plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNTING_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNTING_HOLE_OFFSET).move(y=0))
length_rib = s3d.at(s3d.box("Length rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
width_rib = s3d.at(s3d.box("Width rib", PLATE_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=-2 * RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("Central boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, length_rib, width_rib, boss)
row_pitch = SENSOR_HOLE_SPACING * math.sqrt(3) / 2
sensor_frames = []
for row in range(SENSOR_ROWS):
    x_offset = SENSOR_HOLE_SPACING / 2 if row % 2 else 0
    for col in range(SENSOR_COLS):
        x = col * SENSOR_HOLE_SPACING + x_offset - (SENSOR_COLS - 1) * SENSOR_HOLE_SPACING / 2
        y = row * row_pitch - (SENSOR_ROWS - 1) * row_pitch / 2
        sensor_frames.append(s3d.Frame((x, y, 0)))
s3d.hole(plate, SENSOR_HOLE_DIAMETER, depth=PLATE_THICKNESS + 2 * RIB_HEIGHT + BOSS_HEIGHT + PLATE_THICKNESS + 2 * RIB_HEIGHT + BOSS_HEIGHT, on=sensor_frames)
s3d.at(plate, z=RIB_HEIGHT * 2)