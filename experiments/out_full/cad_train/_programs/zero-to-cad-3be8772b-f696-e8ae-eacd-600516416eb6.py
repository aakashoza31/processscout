import sand3d as s3d
OUTER_DIA = 80
INNER_DIA = 30
BELLOWS_LEN = 80
NUM_RECESSES = 6
RECESS_DEPTH = 4
RECESS_AXIAL_FRAC = 0.8
CHAMFER_DIST = 1
outer_rad = OUTER_DIA / 2
inner_rad = INNER_DIA / 2
wall_thk = outer_rad - inner_rad
recess_axial = BELLOWS_LEN / NUM_RECESSES * RECESS_AXIAL_FRAC
inner_cut_rad = inner_rad + wall_thk - RECESS_DEPTH
profile = [(outer_rad, BELLOWS_LEN - CHAMFER_DIST)]
for i in range(NUM_RECESSES):
    z_center = (i + 0.5) * BELLOWS_LEN / NUM_RECESSES
    z_start = z_center - recess_axial / 2
    z_end = z_center + recess_axial / 2
    profile.extend([(outer_rad, z_end), (inner_cut_rad, z_end), (inner_cut_rad, z_start), (outer_rad, z_start)])
profile.extend([(outer_rad, 0), (inner_rad, 0), (inner_rad, BELLOWS_LEN - CHAMFER_DIST), (inner_rad + CHAMFER_DIST, BELLOWS_LEN), (outer_rad - CHAMFER_DIST, BELLOWS_LEN)])
bellows = s3d.revolve("Bellows", profile)