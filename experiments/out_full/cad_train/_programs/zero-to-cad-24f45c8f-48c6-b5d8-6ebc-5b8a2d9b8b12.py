import sand3d as s3d

FLANGE_OUTER_DIAMETER = 80.0
FLANGE_INNER_DIAMETER = 20.0
FLANGE_HEIGHT = 10.0
LANDING_THICKNESS = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
STUD_COUNT = 6
STUD_HOLE_DIAMETER = 6.5
STUD_COUNTERBORE_DIAMETER = 12.0
STUD_COUNTERBORE_DEPTH = 5.0
STUD_PITCH_RADIUS = 35.0
RIB_COUNT = 4
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
CHAMFER_DISTANCE = 0.5

flange = s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_HEIGHT + LANDING_THICKNESS)
inner_opening = s3d.cylinder("inner opening", FLANGE_INNER_DIAMETER, FLANGE_HEIGHT)
flange = s3d.cut(flange, inner_opening)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
flange = s3d.join(flange, boss)

rib = s3d.box("radial rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT)
rib_frames = s3d.ring(RIB_COUNT, FLANGE_INNER_DIAMETER / 2.0 + RIB_THICKNESS / 2.0)
ribs = s3d.at(rib, on=rib_frames, z=FLANGE_HEIGHT)
flange = s3d.join(flange, ribs)

stud_frames = s3d.ring(STUD_COUNT, STUD_PITCH_RADIUS).turn(rx=180)
s3d.hole(flange, STUD_HOLE_DIAMETER, on=stud_frames, cbore=(STUD_COUNTERBORE_DIAMETER, STUD_COUNTERBORE_DEPTH))
s3d.chamfer(flange, CHAMFER_DISTANCE, angle=30.0)