import sand3d as s3d


def cylindrical_probe():
    rear_endcap = rear_endcap_body()
    part_a_body = spinning_body(rear_endcap, "part_a_body", x=-6.41, y=-0.04, z=4.22, rx=-90, ry=-46.88, rz=-90)
    samplecylinder_body = spinning_body_(
        rear_endcap, "samplecylinder_body", x=-12.11, y=-0.04, z=4.22, rx=90, ry=-43.12, rz=90
    )
    upper_retainer = retainer(samplecylinder_body, "upper_retainer", z=5, rz=89.72)
    lower_retainer = retainer(samplecylinder_body, "lower_retainer", z=-30, rx=180, piece_rz=0)
    front_endcap = endcap(samplecylinder_body, "front_endcap", z=-25, rx=180, rz=-60.53)
    return s3d.assembly(
        "cylindrical_probe", rear_endcap, part_a_body, samplecylinder_body, upper_retainer, lower_retainer, front_endcap
    )


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_a_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def spinning_body_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(samplecylinder_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def retainer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=-8.48):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(retainer_body(f"{name}", rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def endcap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(front_endcap_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def rear_endcap_body():
    piece = probe_endcap("probe_endcap_1")
    piece = s3d.transform(piece, x=-8.86, y=-0.04, z=4.22, rx=90, ry=43.12, rz=-90)
    return s3d.group("rear_endcap", piece)


def part_a_body(name):
    piece = rod(f"{name}_piece", d=0.5, length=50)
    piece = s3d.transform(piece, x=0, y=0, z=25, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def samplecylinder_body(name):
    piece = probe_barrel(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-12.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def retainer_body(name, rz=-8.48):
    piece = rod(f"{name}_piece", d=4.8, length=0.5)
    piece = s3d.transform(piece, x=0, y=0, z=0.25, rx=0, ry=0, rz=rz)
    return s3d.group(name, piece)


def front_endcap_body(name):
    piece = probe_endcap(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=3.25, rx=180, ry=0, rz=0)
    return s3d.group(name, piece)


def probe_endcap(name, d=6, h=6.5, bore=5):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore, depth=h - 1)
    s3d.hole(body, 1.25, on=[(1.5, 0, -2.75), (-1.5, 0, -2.75), (0, -1.5, -2.75), (0, 1.5, -2.75)], depth=1)
    s3d.hole(body, 0.5, on=(0, 0, -2.85), depth=0.8)
    return body


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def probe_barrel(name, body_d=6, body_l=25, end_d=5, end_l=5, bore_d=4, pitch=30):
    body = s3d.extrude(name, s3d.circle(body_d), body_l, both=True)
    end = s3d.extrude("end_shaft", s3d.circle(end_d), end_l, both=True)
    ends = [s3d.at(s3d.copy(end), z=-pitch / 2), s3d.at(end, z=pitch / 2)]
    s3d.join(body, ends)
    s3d.hole(body, bore_d, depth=body_l + 2 * end_l)
    return body
