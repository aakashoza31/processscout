import sand3d as s3d

TOTAL_LENGTH = 70.0
MAIN_WIDTH = 20.0
LEG_WIDTH = 10.0
LEG_HEIGHT = 30.0
SHEET_THICKNESS = 3.0
RELIEF_WIDTH = 8.0
RELIEF_HEIGHT = 12.0
FILLET_RADIUS = 0.25
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 3.0
HOLE_PITCH = 15.0
NUM_HOLES = 3

main_area = TOTAL_LENGTH * MAIN_WIDTH
leg_area = (TOTAL_LENGTH - LEG_WIDTH) * LEG_HEIGHT
workplane_x = (main_area * TOTAL_LENGTH / 2 + leg_area * (TOTAL_LENGTH - LEG_WIDTH) / 2) / (main_area + leg_area)
workplane_y = (main_area * MAIN_WIDTH / 2 + leg_area * (MAIN_WIDTH + LEG_HEIGHT / 2)) / (main_area + leg_area)
relief_x = workplane_x + TOTAL_LENGTH - LEG_WIDTH / 2 - TOTAL_LENGTH
relief_y = workplane_y + MAIN_WIDTH + LEG_HEIGHT / 2 - (MAIN_WIDTH + LEG_HEIGHT)
hole_center_x = workplane_x + HOLE_PITCH / 2 - TOTAL_LENGTH / 2 + (NUM_HOLES - 1) * HOLE_PITCH / 2
hole_center_y = workplane_y + MAIN_WIDTH / 2 - (MAIN_WIDTH + LEG_HEIGHT) / 2

part = s3d.extrude("Part", s3d.poly([(-TOTAL_LENGTH / 2, -(MAIN_WIDTH + LEG_HEIGHT) / 2), (TOTAL_LENGTH / 2, -(MAIN_WIDTH + LEG_HEIGHT) / 2), (TOTAL_LENGTH / 2, -(LEG_HEIGHT - MAIN_WIDTH) / 2), (TOTAL_LENGTH / 2 - LEG_WIDTH, -(LEG_HEIGHT - MAIN_WIDTH) / 2), (TOTAL_LENGTH / 2 - LEG_WIDTH, (MAIN_WIDTH + LEG_HEIGHT) / 2), (-TOTAL_LENGTH / 2, (MAIN_WIDTH + LEG_HEIGHT) / 2)]), SHEET_THICKNESS)
s3d.pocket(part, s3d.rect(RELIEF_WIDTH, RELIEF_HEIGHT), depth=SHEET_THICKNESS, on=s3d.Frame((relief_x, relief_y, SHEET_THICKNESS)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_PITCH).move(x=hole_center_x, y=hole_center_y))
s3d.chamfer(part, CHAMFER_DISTANCE, angle=45)
s3d.fillet(part, FILLET_RADIUS)
