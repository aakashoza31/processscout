import sand3d as s3d


def telescoping_sleeve_assembly():
    fixed_shaft = fixed_shaft_body()
    shaft_end = end(fixed_shaft, "shaft_end", y=-0.04, z=103.38)
    rotating_collar = collar(shaft_end, "rotating_collar", z=20)
    sliding_sleeve = sleeve(shaft_end, "sliding_sleeve")
    sleeve_end = spinning_end(sliding_sleeve, "sleeve_end", z=-103.4, rx=-180)
    return s3d.assembly(
        "telescoping_sleeve_assembly", fixed_shaft, shaft_end, rotating_collar, sliding_sleeve, sleeve_end
    )


def end(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_end = s3d.at(shaft_end_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", shaft_end, frame, kind="continuous")
    return shaft_end


def collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_collar = s3d.at(rotating_collar_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_collar, frame, kind="continuous")
    return rotating_collar


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sleeve = s3d.at(sliding_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_sleeve, frame, kind="prismatic", range=(0, 23.4))
    return sliding_sleeve


def spinning_end(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sleeve_end = s3d.at(sleeve_end_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", sleeve_end, frame, kind="continuous")
    return sleeve_end


def fixed_shaft_body():
    central_shaft_piece = central_shaft("central_shaft")
    central_shaft_piece = s3d.transform(central_shaft_piece, x=0, y=-0.04, z=63.38, rx=180, ry=0, rz=0)
    return s3d.group("fixed_shaft", central_shaft_piece)


def shaft_end_body(name):
    shaft_end_piece = shaft_end_cap(f"{name}_piece")
    shaft_end_piece = s3d.transform(shaft_end_piece, x=0, y=0, z=10, rx=0, ry=0, rz=0)
    return s3d.group(name, shaft_end_piece)


def rotating_collar_body(name):
    rotating_collar_piece = tube(f"{name}_piece", d=76, length=40, bore=70)
    rotating_collar_piece = s3d.transform(rotating_collar_piece, x=0, y=0, z=-20, rx=0, ry=0, rz=0)
    return s3d.group(name, rotating_collar_piece)


def sliding_sleeve_body(name):
    sliding_sleeve_piece = tube(f"{name}_piece", d=70, length=100, bore=64)
    sliding_sleeve_piece = s3d.transform(sliding_sleeve_piece, x=0, y=0, z=-53.4, rx=0, ry=0, rz=0)
    return s3d.group(name, sliding_sleeve_piece)


def sleeve_end_body(name):
    sleeve_end_piece = sleeve_end_plate(f"{name}_piece")
    sleeve_end_piece = s3d.transform(sleeve_end_piece, x=0, y=0, z=-7.5, rx=0, ry=0, rz=0)
    return s3d.group(name, sleeve_end_piece)


def central_shaft(name, diameter=40, length=80, bore_d=6, bore_length=25):
    bevel_h = (diameter - (diameter - 6)) / 2
    shaft_h = length - bevel_h
    body = s3d.extrude(name, s3d.circle(diameter), shaft_h)
    bevel = s3d.at(s3d.cone(name + "_chamfer", diameter, bevel_h, d2=diameter - 6), z=shaft_h)
    s3d.join(body, bevel)
    s3d.hole(body, bore_d, depth=bore_length, on=body.face("bottom"))
    return s3d.at(body, z=-length / 2)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def shaft_end_cap(name, diameter=70, thickness=20, bore_d=6, bore_length=17, sink_d=12):
    cap = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(cap, bore_d, depth=bore_length, csk=(sink_d, 90), on=cap.face("top"))
    return cap


def sleeve_end_plate(name):
    return s3d.at(s3d.extrude(name, s3d.circle(64.0), 15.0, both=True))
