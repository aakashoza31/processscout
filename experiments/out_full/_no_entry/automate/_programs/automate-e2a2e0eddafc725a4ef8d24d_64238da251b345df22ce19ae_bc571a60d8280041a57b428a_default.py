import sand3d as s3d


def adjustable_support():
    bracket = bracket_body()
    adjustable_rod = rod(bracket, "adjustable_rod", x=61.63, y=-10.47, z=75.03)
    return s3d.assembly("adjustable_support", bracket, adjustable_rod)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_rod = s3d.at(adjustable_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjustable_rod, frame, kind="prismatic", range=(-15, 15))
    s3d.joint(f"{name}_spin", adjustable_rod, frame, kind="continuous")
    return adjustable_rod


def bracket_body():
    pivot_bracket_piece = pivot_bracket("pivot_bracket_piece")
    s3d.transform(pivot_bracket_piece, x=0.02, y=0.04, z=71.99, rz=-9.68)
    return s3d.group("bracket", pivot_bracket_piece)


def adjustable_rod_body(name):
    adjustable_rod_piece = support_rod(f"{name}_piece")
    return s3d.group(name, adjustable_rod_piece)


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(30.0), 150.0, both=True))


def pivot_bracket(
    name,
    length=185,
    width=75,
    height=70,
    base_length=100,
    base_t=15,
    web_t=25,
    cheek_t=7.5,
    eye_d=60,
    eye_h=20,
    bore_d=35,
    pivot_d=40,
    cheek_d=70,
):
    left = -length / 2
    foot = left + base_length
    bottom = -height / 2
    pivot_x = foot + pivot_d / 2
    pivot_z = bottom + base_t + bore_d / 2
    eye_x = length / 2 - eye_d / 2
    top = height / 2
    base = s3d.at(
        s3d.extrude(name, s3d.rect(base_length, width), base_t, both=True),
        x=left + base_length / 2,
        z=bottom + base_t / 2,
    )
    outline = s3d.poly(
        [
            (left, bottom + base_t),
            s3d.spline(
                [
                    (left, bottom + base_t),
                    (left + base_length / 8, 2),
                    (left + base_length / 2, 23),
                    (eye_x - eye_d / 2, top),
                ],
                tangents=((0, 1), (1, 0)),
            ),
            (eye_x, top),
            (eye_x, top - eye_h),
            (eye_x - bore_d / 2, top - eye_h),
            (eye_x - bore_d / 2, pivot_z + pivot_d / 2),
            (pivot_x, pivot_z + pivot_d / 2),
            s3d.arc(center=(pivot_x, pivot_z), r=pivot_d / 2, start=90, end=180),
            (foot, bottom + base_t),
        ]
    )
    web = s3d.at(s3d.extrude("web", outline, web_t, both=True), rx=90)
    cheek_profile = s3d.poly(
        [
            (pivot_x - cheek_d / 2, bottom + base_t),
            (pivot_x - cheek_d / 2, pivot_z),
            s3d.arc(center=(pivot_x, pivot_z), r=cheek_d / 2, start=180, end=100),
            (eye_x - bore_d / 2, top - base_t / 5),
            (eye_x - bore_d / 2, pivot_z + pivot_d / 2),
            (pivot_x, pivot_z + pivot_d / 2),
            s3d.arc(center=(pivot_x, pivot_z), r=pivot_d / 2, start=90, end=180),
            (foot, bottom + base_t),
        ]
    )
    cheek = s3d.at(s3d.extrude("cheek", cheek_profile, cheek_t, both=True), rx=90, y=(web_t + cheek_t) / 2)
    twin = s3d.transform(s3d.copy(cheek), mirror="y")
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), eye_h, both=True), x=eye_x, z=top - eye_h / 2)
    result = s3d.join(base, web, cheek, twin, eye)
    return eye_bore(result, bore_d, eye_x, top)


def eye_bore(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, z)))
