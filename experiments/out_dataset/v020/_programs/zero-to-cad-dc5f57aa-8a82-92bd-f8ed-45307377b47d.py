import sand3d as s3d
BEAM_LENGTH = 100.0
WEB_HEIGHT = 30.0
WEB_THICKNESS = 5.0
FLANGE_WIDTH = 20.0
FLANGE_THICKNESS = 8.0
CHAMFER_DIST = 0.8
HOLE_DIAMETER = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
RIB_LENGTH = 12.0
RIB_SPACING = 20.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = WEB_THICKNESS - 2.0
section = s3d.poly([(0,0),(0,WEB_HEIGHT),(WEB_THICKNESS,WEB_HEIGHT),(WEB_THICKNESS+FLANGE_WIDTH,WEB_HEIGHT),(WEB_THICKNESS+FLANGE_WIDTH,WEB_HEIGHT-FLANGE_THICKNESS),(WEB_THICKNESS,WEB_HEIGHT-FLANGE_THICKNESS),(WEB_THICKNESS,0)])
beam_frame = s3d.Frame((-BEAM_LENGTH/2,-12.5,0), normal=(1,0,0), up=(0,0,1))
beam = s3d.extrude("beam", section, BEAM_LENGTH, on=beam_frame)
s3d.hole(beam, HOLE_DIAMETER, on=s3d.Frame((0,2.5,0), normal=(0,0,1)))
rib_profile = s3d.poly([(-2,7.5),(0,7.5),(0,22.5),(-2,22.5)])
rib1 = s3d.extrude("rib1", rib_profile, RIB_LENGTH, on=s3d.Frame((-30,-12.5,0), normal=(1,0,0), up=(0,0,1)))
rib2 = s3d.extrude("rib2", rib_profile, RIB_LENGTH, on=s3d.Frame((-10,-12.5,0), normal=(1,0,0), up=(0,0,1)))
rib3 = s3d.extrude("rib3", rib_profile, RIB_LENGTH, on=s3d.Frame((10,-12.5,0), normal=(1,0,0), up=(0,0,1)))
rib4 = s3d.extrude("rib4", rib_profile, RIB_LENGTH, on=s3d.Frame((30,-12.5,0), normal=(1,0,0), up=(0,0,1)))
s3d.join(beam, rib1, rib2, rib3, rib4)
