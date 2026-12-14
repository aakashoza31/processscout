import sand3d as s3d


def rotary_cage():
    spindle = spindle_body()
    rotating_cage = cage(spindle, "rotating_cage", x=0.01, y=-0.04, z=104.91)
    return s3d.assembly("rotary_cage", spindle, rotating_cage)


def cage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_cage = s3d.at(rotating_cage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_cage, frame, kind="continuous")
    return rotating_cage


def spindle_body():
    drive_shaft_piece = s3d.transform(drive_shaft("drive_shaft_piece"), x=0.01, y=-0.04, z=58.81)
    return s3d.group("spindle", drive_shaft_piece)


def rotating_cage_body(name):
    rotating_cage_piece = s3d.transform(rotor_cage(f"{name}_piece"), z=-52.45, rz=-90)
    return s3d.group(name, rotating_cage_piece)


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 92.2, both=True))


def rotor_cage(
    name,
    diameter=76.2,
    height=104.9,
    plate=3.3,
    bore_d=12.7,
    web_t=1.5,
    web_inner=19.2,
    web_outer=34.23,
    skew=1.7,
    hole_d=2.8,
    hole_pitch=14,
):
    bottom = s3d.at(s3d.extrude(name, s3d.circle(diameter), plate, both=True), z=-(height - plate) / 2)
    top = s3d.at(s3d.extrude("top", s3d.circle(diameter), plate, both=True), z=(height - plate) / 2)
    cage = s3d.join(bottom, top)
    cage = add_vanes(cage, height - 2 * plate, web_t, web_inner, web_outer, skew)
    s3d.hole(cage, bore_d)
    s3d.hole(cage, hole_d, on=s3d.grid(2, 2, hole_pitch, hole_pitch))
    return cage


def add_vanes(cage, height, thickness, inner, outer, skew):
    outline = s3d.poly(
        [
            (-skew - thickness / 2, inner),
            (-thickness / 2, outer),
            (thickness / 2, outer),
            (-skew + thickness / 2, inner),
        ]
    )
    vane = s3d.extrude("vane", outline, height, both=True)
    return s3d.join(cage, s3d.at(vane, on=s3d.ring(10, 0)))
