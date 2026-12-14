import sand3d as s3d

CORE_SIZE = 30.0
FLANGE_LENGTH = 30.0
FLANGE_WIDTH = 20.0
THICKNESS = 10.0
CAVITY_WIDTH = 20.0
CAVITY_DEPTH = 6.0
CHAMFER_SIZE = 2.0
OVERLAP = 0.5

h_core = CORE_SIZE / 2
h_flange_len = FLANGE_LENGTH / 2
h_flange_w = FLANGE_WIDTH / 2
base = s3d.box("Part", CORE_SIZE, CORE_SIZE, THICKNESS)


def flange(direction):
    if direction == "right":
        arm = s3d.at(s3d.box("Flange arm", FLANGE_LENGTH, FLANGE_WIDTH, THICKNESS), x=h_core + h_flange_len)
        leg = s3d.at(s3d.box("Flange leg", FLANGE_WIDTH, FLANGE_WIDTH, THICKNESS), x=h_core + FLANGE_LENGTH + h_flange_w - OVERLAP, y=h_flange_w)
    elif direction == "left":
        arm = s3d.at(s3d.box("Flange arm", FLANGE_LENGTH, FLANGE_WIDTH, THICKNESS), x=-h_core - h_flange_len)
        leg = s3d.at(s3d.box("Flange leg", FLANGE_WIDTH, FLANGE_WIDTH, THICKNESS), x=-h_core - FLANGE_LENGTH - h_flange_w + OVERLAP, y=h_flange_w)
    elif direction == "up":
        arm = s3d.at(s3d.box("Flange arm", FLANGE_WIDTH, FLANGE_LENGTH, THICKNESS), y=h_core + h_flange_len)
        leg = s3d.at(s3d.box("Flange leg", FLANGE_WIDTH, FLANGE_WIDTH, THICKNESS), x=h_flange_w, y=h_core + FLANGE_LENGTH + h_flange_w - OVERLAP)
    else:
        arm = s3d.at(s3d.box("Flange arm", FLANGE_WIDTH, FLANGE_LENGTH, THICKNESS), y=-h_core - h_flange_len)
        leg = s3d.at(s3d.box("Flange leg", FLANGE_WIDTH, FLANGE_WIDTH, THICKNESS), x=h_flange_w, y=-h_core - FLANGE_LENGTH - h_flange_w + OVERLAP)
    return s3d.join(arm, leg)

flanges = [flange("right"), flange("left"), flange("up"), flange("down")]
s3d.join(base, flanges)
cutter = s3d.at(s3d.box("Cavity cutter", CAVITY_WIDTH, CAVITY_WIDTH, CAVITY_DEPTH + THICKNESS), z=THICKNESS - CAVITY_DEPTH + THICKNESS / 2)
s3d.cut(base, cutter)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")