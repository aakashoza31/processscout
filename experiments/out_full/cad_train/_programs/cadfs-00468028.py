import sand3d as s3d

ORIGIN = 0
LENGTH = 140
END_INSET = 20
SIDE_DROP = 20
DEPTH = 47
OFFSET_DISTANCE = 25

profile = s3d.poly([(-LENGTH / 2, SIDE_DROP / 2), (LENGTH / 2, SIDE_DROP / 2), (LENGTH / 2 - END_INSET, -SIDE_DROP / 2), (-LENGTH / 2 + END_INSET, -SIDE_DROP / 2)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)