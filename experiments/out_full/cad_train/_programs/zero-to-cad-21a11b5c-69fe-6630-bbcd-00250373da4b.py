import sand3d as s3d
BEAM_LENGTH = 80.0
TOTAL_HEIGHT = 30.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 8.0
WEB_THICKNESS = 5.0
CHAMFER_DISTANCE = 0.5
HOLE_RADIUS = 2.0
RIB_WIDTH = 10.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 6.0
half_outer = FLANGE_WIDTH / 2.0
half_inner = WEB_THICKNESS / 2.0
profile = [(-half_outer, -TOTAL_HEIGHT / 2.0 - 0.5), (half_outer, -TOTAL_HEIGHT / 2.0 - 0.5), (half_outer, -TOTAL_HEIGHT / 2.0 + FLANGE_THICKNESS - 0.5), (half_inner, -TOTAL_HEIGHT / 2.0 + FLANGE_THICKNESS - 0.5), (half_inner, TOTAL_HEIGHT / 2.0 - FLANGE_THICKNESS - 0.5), (half_outer, TOTAL_HEIGHT / 2.0 - FLANGE_THICKNESS - 0.5), (half_outer, TOTAL_HEIGHT / 2.0 - 0.5), (-half_outer, TOTAL_HEIGHT / 2.0 - 0.5), (-half_outer, TOTAL_HEIGHT / 2.0 - FLANGE_THICKNESS - 0.5), (-half_inner, TOTAL_HEIGHT / 2.0 - FLANGE_THICKNESS - 0.5), (-half_inner, -TOTAL_HEIGHT / 2.0 + FLANGE_THICKNESS - 0.5), (-half_outer, -TOTAL_HEIGHT / 2.0 + FLANGE_THICKNESS - 0.5)]
beam = s3d.extrude("Beam", profile, BEAM_LENGTH)
s3d.hole(beam, HOLE_RADIUS * 2)
boss = s3d.at(s3d.box("Boss", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), y=FLANGE_WIDTH / 4.0 - 0.5, z=BEAM_LENGTH)
s3d.join(beam, boss)
s3d.chamfer(beam, CHAMFER_DISTANCE, edges="side")