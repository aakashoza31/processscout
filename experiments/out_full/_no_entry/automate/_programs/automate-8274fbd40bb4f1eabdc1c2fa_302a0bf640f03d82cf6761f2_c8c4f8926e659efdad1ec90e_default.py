import sand3d as s3d


def rotating_shaft():
    stationary_core = stationary_core_body()
    rotating_sleeve = sleeve(stationary_core, "rotating_sleeve", x=-9.98, y=0.01, z=20.99, ry=90)
    return s3d.assembly("rotating_shaft", stationary_core, rotating_sleeve)


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_sleeve = s3d.at(rotating_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_sleeve, frame, kind="continuous")
    return rotating_sleeve


def stationary_core_body():
    end_plug = s3d.transform(rod("end_plug", d=25.95, length=25), x=69.52, y=0.01, z=20.99)
    inner_rod = s3d.transform(rod("inner_rod", d=25.4, length=134), x=-9.98, y=0.01, z=20.99)
    return s3d.group("stationary_core", end_plug, inner_rod)


def rotating_sleeve_body(name):
    rotating_sleeve_piece = s3d.transform(outer_sleeve(f"{name}_piece"), z=-0.5, ry=-90)
    return s3d.group(name, rotating_sleeve_piece)


def outer_sleeve(name, length=143, diameter=42, bore_d=26, step_d=31.71, step_length=22.72, step_x=20.14):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90)
    bore_length = length - 5
    bore_center = 2.5
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), bore_length, both=True), ry=90, x=bore_center)
    s3d.cut(body, bore)
    step = s3d.at(s3d.extrude("step", s3d.circle(step_d), step_length, both=True), ry=90, x=step_x)
    s3d.cut(body, step)
    return body


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)
