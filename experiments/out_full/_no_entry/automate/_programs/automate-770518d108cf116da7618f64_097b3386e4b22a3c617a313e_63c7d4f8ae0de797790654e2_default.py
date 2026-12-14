import sand3d as s3d


def parallel_jaw_clamp():
    stationary_jaw = stationary_jaw_body()
    moving_jaw = jaw(stationary_jaw, "moving_jaw", x=-29.53, y=0.04, z=67.83)
    return s3d.assembly("parallel_jaw_clamp", stationary_jaw, moving_jaw)


def jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_jaw = s3d.at(moving_jaw_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_jaw, frame, kind="prismatic", range=(-71.4, 3.6))
    return moving_jaw


def stationary_jaw_body():
    upper_clamp_arm_piece = s3d.transform(upper_clamp_arm("stationary_jaw_piece"), x=-0.03, y=0.04, z=5.99, rx=180)
    guide_pin_piece = s3d.transform(guide_pin("stationary_jaw_guide_pin"), x=-29.53, y=0.04, z=49.49)
    return s3d.group("stationary_jaw", upper_clamp_arm_piece, guide_pin_piece)


def moving_jaw_body(name):
    moving_jaw_piece = s3d.transform(lower_clamp_arm(f"{name}_piece"), x=29.5, z=9.58)
    return s3d.group(name, moving_jaw_piece)


def upper_clamp_arm(
    name,
    w=75,
    d=12,
    h=12,
    ramp_length=30,
    tip=2,
    bore_d=6,
    bore_x=0.5,
    pilot_d=1.5,
    pilot_x=-7.5,
    pilot_y=-0.26,
    recess_d=5,
    recess_x=-29.5,
    recess_depth=4,
):
    outline = s3d.poly([(-w / 2, 0), (w / 2, 0), (w / 2, tip), (w / 2 - ramp_length, h), (-w / 2, h)])
    body = s3d.extrude(name, outline, d, both=True)
    body = s3d.at(body, rx=90, z=-h / 2)
    body = drill_arm(body, bore_d, bore_x, pilot_d, pilot_x, pilot_y, recess_d, recess_x, recess_depth, h)
    return body


def drill_arm(body, bore_d, bore_x, pilot_d, pilot_x, pilot_y, recess_d, recess_x, recess_depth, h):
    s3d.hole(body, bore_d, on=s3d.Frame((bore_x, 0, h / 2)), depth=h)
    s3d.hole(body, pilot_d, on=s3d.Frame((pilot_x, pilot_y, h / 2)), depth=h / 2)
    body = s3d.transform(body, rx=180)
    s3d.hole(body, recess_d, on=s3d.Frame((recess_x, 0, h / 2)), depth=recess_depth)
    return s3d.transform(body, rx=180)


def lower_clamp_arm(
    name,
    length=75,
    width=12,
    height=12,
    ramp_run=30,
    tip_height=2.5,
    small_bore=5,
    large_bore=6,
    end_pitch=8,
    bore_pitch=30,
):
    outline = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, tip_height - height / 2),
            (length / 2 - ramp_run, height / 2),
            (-length / 2, height / 2),
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, width, both=True), rx=90)
    lower_clamp_arm_drill_arm(arm, small_bore, large_bore, -length / 2 + end_pitch, bore_pitch)
    return arm


def lower_clamp_arm_drill_arm(arm, small_d, large_d, first_x, pitch):
    s3d.hole(arm, small_d, on=(first_x, 0))
    s3d.hole(arm, large_d, on=(first_x + pitch, 0))


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.0), 75.0, both=True))
