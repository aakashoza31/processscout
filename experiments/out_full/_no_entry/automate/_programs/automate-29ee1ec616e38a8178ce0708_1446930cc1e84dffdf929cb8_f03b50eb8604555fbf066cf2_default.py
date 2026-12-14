import sand3d as s3d


def grooved_pulley_shaft():
    fixed_shaft = fixed_shaft_body()
    rotating_pulley = pulley(fixed_shaft, "rotating_pulley", x=-0.03, y=-0.03, z=20.05)
    return s3d.assembly("grooved_pulley_shaft", fixed_shaft, rotating_pulley)


def pulley(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_pulley = s3d.at(rotating_pulley_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_pulley, frame, kind="continuous")
    return rotating_pulley


def fixed_shaft_body():
    piece = s3d.transform(shaft("shaft"), x=-0.03, y=-0.03, z=20.05)
    return s3d.group("fixed_shaft", piece)


def rotating_pulley_body(name):
    rotating_pulley_piece = s3d.transform(grooved_pulley(f"{name}_piece"))
    return s3d.group(name, rotating_pulley_piece)


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.4), 40.0, both=True))


def grooved_pulley(name, diameter=20, height=8.75, bore_d=5.5, shaft_length=2.88, pitch=5.88, groove_depth=2.2):
    radius = diameter / 2
    half_height = height / 2
    groove_half = (height - pitch) / 2
    profile = [
        (0, -half_height),
        (radius, -half_height),
        (radius, -groove_half),
        (radius - groove_depth, 0),
        (radius, groove_half),
        (radius, half_height),
        (0, half_height),
    ]
    pulley = s3d.revolve(name, profile)
    s3d.hole(pulley, bore_d)
    return pulley
