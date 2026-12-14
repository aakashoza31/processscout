import sand3d as s3d


def part_e_assembly():
    frame_ = frame_body()
    left_brace_carriage = brace_carriage(frame_, "left_brace_carriage", x=24.67, y=50.66, z=170.46, ry=90)
    right_brace_carriage = brace_carriage(
        frame_, "right_brace_carriage", x=-37.9, y=-64.64, z=170.46, ry=90, piece_rx=45, range=(-88, 149.1)
    )
    lever = lever_assembly(frame_, "lever", x=-32.23, y=-1.14, z=54.79, rx=-90, ry=-78.79)
    rear_brace_carriage = brace_carriage(
        frame_, "rear_brace_carriage", x=24.98, y=-64.64, z=170.46, ry=90, range=(-150.8, 86.2)
    )
    return s3d.assembly(
        "part_e_assembly", frame_, left_brace_carriage, right_brace_carriage, lever, rear_brace_carriage
    )


def brace_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rx=135, range=(-150.5, 86.5)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(brace_carriage_body(name, rx=piece_rx), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=range)
    return carriage


def lever_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(lever_body(name), on=frame)
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def frame_body():
    pieces = [
        s3d.transform(block("end_crossbar_1", 101.36, 12.78, 12.7), x=-178.34, y=-0.01, z=176.81, rz=90),
        s3d.transform(block("base_crossbar", 12.7, 128.46, 12.53), x=-19.3, y=-0.41, z=24.21),
        s3d.transform(perforated_upright("perforated_upright_1"), x=-32.19, y=58.26, z=94.2, rx=180, rz=90),
        s3d.transform(block("side_rail_1", 305.08, 13.95, 12.7), x=-32.19, y=57.64, z=176.81),
        s3d.transform(block("end_crossbar_2", 101.36, 12.78, 12.7), x=113.96, y=-0.01, z=176.81, rz=90),
        s3d.transform(perforated_upright("perforated_upright_2"), x=-32.19, y=-58.29, z=94.2, rx=180, rz=-90),
        s3d.transform(block("side_rail_2", 305.08, 13.95, 12.7), x=-32.19, y=-57.66, z=176.81),
        s3d.transform(diagonal_brace("diagonal_brace_3"), x=-63.77, y=58.26, z=145.42, rx=45, rz=90),
        s3d.transform(pivot_pin("pivot_pin"), x=-32.23, y=-1.14, z=54.79, rz=90),
    ]
    return s3d.group("frame", *pieces)


def brace_carriage_body(name, rx=135):
    piece = s3d.transform(diagonal_brace(f"{name}_piece"), x=25.04, y=6.35, z=-24.85, rx=rx, rz=-90)
    return s3d.group(name, piece)


def lever_body(name):
    bushing = s3d.transform(pivot_bushing(f"{name}_pivot_bushing"), x=-5.7, y=210.4, z=0, ry=-90)
    arm = s3d.transform(lever_arm(f"{name}_lever_arm"), x=0.65, y=57.1, z=-4.73, rx=180, rz=180)
    return s3d.group(name, bushing, arm)


def block(name, sx=101.36, sy=12.78, sz=12.7):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def perforated_upright(name, w=12.7, d=13.07, h=152.52):
    post = s3d.extrude(name + "_body", s3d.rect(w, d), h, both=True)
    s3d.hole(post, 4.5, on=s3d.local(post, y=0.04, z=62.97, ry=90))
    s3d.hole(post, 4.83, on=s3d.local(post, y=-0.22, z=50.93, ry=90))
    s3d.hole(post, 5.16, on=s3d.local(post, y=0.04, z=39.41, ry=90))
    s3d.hole(post, 5.47, on=s3d.local(post, y=0.3, z=25.54, ry=90))
    return post


def diagonal_brace(name, x=12.7, y=83.26, z=12.98):
    end_run = z
    profile = s3d.poly([(z / 2, -y / 2), (-z / 2, -y / 2 + end_run), (-z / 2, y / 2 - end_run), (z / 2, y / 2)])
    return s3d.at(s3d.extrude(name, profile, x, both=True), ry=90)


def pivot_bushing(name, d=21.18, h=12.7, bore_d=17.2, bore_h=10.16):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d, depth=bore_h, on=s3d.local(body, z=h / 2))
    return body


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.5), 127.0, both=True), ry=90)


def lever_arm(name, w=12.7, length=306.59, t=9.45):
    arm = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    holes = [
        (-12.52, 0.65, 5.33),
        (-57.1, 0.65, 5.41),
        (-41.98, 0.91, 5.46),
        (-76.74, 0.65, 5.72),
        (-27.11, 0.65, 5.93),
        (-0.84, 0.38, 6.05),
    ]
    for y, x, diameter in holes:
        s3d.hole(arm, diameter, on=(x, y))
    return arm
