import sand3d as s3d

KNOB_LENGTH = 80.0
KNOB_WIDTH = 40.0
BASE_HEIGHT = 12.0
WALL_THICKNESS = 2.0
SHOULDER_HEIGHT = 6.0
SHOULDER_REDUCTION = 10.0
SHOULDER_FILLET = 1.5
RIB_THICKNESS = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
BORE_DIAMETER = 8.0
EDGE_CHAMFER = 0.5

base = s3d.box("Knob", KNOB_LENGTH, KNOB_WIDTH, BASE_HEIGHT)
side_y = s3d.grid(1, 4, 0, RIB_SPACING).move(x=KNOB_LENGTH / 2 + RIB_THICKNESS / 2)
side_y_other = s3d.grid(1, 4, 0, RIB_SPACING).move(x=-KNOB_LENGTH / 2 - RIB_THICKNESS / 2)
end_x = s3d.grid(7, 1, RIB_SPACING, 0).move(y=KNOB_WIDTH / 2 + RIB_THICKNESS / 2)
end_x_other = s3d.grid(7, 1, RIB_SPACING, 0).move(y=-KNOB_WIDTH / 2 - RIB_THICKNESS / 2)
ribs = s3d.at(s3d.box("Side ribs", RIB_THICKNESS, RIB_WIDTH, BASE_HEIGHT), on=side_y)
ribs_other = s3d.at(s3d.box("Other side ribs", RIB_THICKNESS, RIB_WIDTH, BASE_HEIGHT), on=side_y_other)
end_ribs = s3d.at(s3d.box("End ribs", RIB_WIDTH, RIB_THICKNESS, BASE_HEIGHT), on=end_x)
end_ribs_other = s3d.at(s3d.box("Other end ribs", RIB_WIDTH, RIB_THICKNESS, BASE_HEIGHT), on=end_x_other)
s3d.join(base, ribs, ribs_other, end_ribs, end_ribs_other)
s3d.hole(base, BORE_DIAMETER)
shoulder = s3d.extrude("Shoulder", s3d.rect(KNOB_LENGTH - 2 * SHOULDER_REDUCTION, KNOB_WIDTH - 2 * SHOULDER_REDUCTION, r=SHOULDER_FILLET), SHOULDER_HEIGHT)
shoulder = s3d.at(shoulder, z=BASE_HEIGHT)
s3d.chamfer(shoulder, EDGE_CHAMFER, edges="top", angle=45)
s3d.join(base, shoulder)
