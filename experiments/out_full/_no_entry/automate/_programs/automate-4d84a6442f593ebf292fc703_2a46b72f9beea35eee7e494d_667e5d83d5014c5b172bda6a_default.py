import sand3d as s3d


def hex_nut_and_washer():
    nut_fixed = nut_fixed_body()
    washer_rotor = rotor(nut_fixed, "washer_rotor", x=0.03, y=-0.04, z=9.8)
    return s3d.assembly("hex_nut_and_washer", nut_fixed, washer_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    washer_rotor = s3d.at(washer_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", washer_rotor, frame, kind="continuous")
    return washer_rotor


def nut_fixed_body():
    hex_nut_piece = hex_nut("nut_fixed_piece")
    hex_nut_piece = s3d.transform(hex_nut_piece, x=0.03, y=-0.04, z=5.32, rx=0, ry=0, rz=0)
    return s3d.group("nut_fixed", hex_nut_piece)


def washer_rotor_body(name):
    flat_washer_piece = flat_washer(f"{name}_piece")
    flat_washer_piece = s3d.transform(flat_washer_piece, x=0, y=0, z=0.24, rx=0, ry=0, rz=0)
    return s3d.group(name, flat_washer_piece)


def flat_washer(name):
    ob = s3d.extrude(name, s3d.circle(9.53), 1.25, both=True)
    s3d.hole(ob, 4.78)
    return s3d.at(ob)


def hex_nut(name, across=32.85, thickness=10.67, bore_d=17.33, rim_d=19.05):
    body = s3d.extrude(name, s3d.polygon(6, across), thickness, both=True)
    body = s3d.at(body, rz=90)
    s3d.hole(body, bore_d)
    return body
