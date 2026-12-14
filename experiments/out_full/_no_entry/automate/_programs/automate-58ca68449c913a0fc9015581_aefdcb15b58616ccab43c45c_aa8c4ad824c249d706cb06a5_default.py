import sand3d as s3d


def telescoping_tube_assembly():
    fixed_guide = fixed_guide_body()
    upper_clamp = clamps(fixed_guide, "upper_clamp", x=0.04, y=0.03, z=156.45, rx=180, rz=-90)
    side_clamp = clamps(fixed_guide, "side_clamp", x=0.04, y=0.03, z=98.77, rx=180, range=(-141.3, 78.7))
    end_clamp = clamps(fixed_guide, "end_clamp", x=0.04, y=0.03, z=108.42, range=(-108.4, 111.6))
    upper_washer = washers(fixed_guide, "upper_washer", x=0.04, y=0.03, z=17.91)
    outer_sleeve_carriage = carriage(fixed_guide, "outer_sleeve_carriage", x=0.04, y=0.03, z=120.05, rx=180)
    inner_sleeve_carriage = sliding_spinning_carriage(
        fixed_guide, "inner_sleeve_carriage", x=0.04, y=0.03, z=120.05, rx=180
    )
    lower_washer = washers(
        fixed_guide, "lower_washer", x=0.04, y=0.03, z=114.86, piece_rx=0, piece_rz=-30.18, range=(-162.9, 71.1)
    )
    return s3d.assembly(
        "telescoping_tube_assembly",
        fixed_guide,
        upper_clamp,
        side_clamp,
        end_clamp,
        upper_washer,
        outer_sleeve_carriage,
        inner_sleeve_carriage,
        lower_washer,
    )


def clamps(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-83.6, 136.4)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamp = s3d.at(clamp_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", clamp, frame, kind="prismatic", range=range)
    return clamp


def washers(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rx=180, piece_rz=-11.3, range=(-65.9, 168.1)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    washer = s3d.at(washer_body(f"{name}", rx=piece_rx, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_slide", washer, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", washer, frame, kind="continuous")
    return washer


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(outer_sleeve_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=(-72.8, 67.2))
    s3d.joint(f"{name}_spin", carriage_body, frame, kind="continuous")
    return carriage_body


def sliding_spinning_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage_body = s3d.at(inner_sleeve_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage_body, frame, kind="prismatic", range=(-72.4, 67.6))
    s3d.joint(f"{name}_spin", carriage_body, frame, kind="continuous")
    return carriage_body


def fixed_guide_body():
    guide_tube_piece = tube("guide_tube_piece", d=29, length=240, bore=25)
    guide_tube_piece = s3d.transform(guide_tube_piece, x=0.04, y=0.03, z=120.05)
    return s3d.group("fixed_guide", guide_tube_piece)


def clamp_body(name):
    clamp_piece = clamp_block(f"{name}_piece")
    clamp_piece = s3d.transform(clamp_piece, x=0, y=0, z=10, rz=90)
    return s3d.group(name, clamp_piece)


def washer_body(name, rx=180, rz=-11.3):
    washer_piece = retaining_washer(f"{name}_piece")
    washer_piece = s3d.transform(washer_piece, x=0, y=0, z=51.07, rx=rx, rz=rz)
    return s3d.group(name, washer_piece)


def outer_sleeve_carriage_body(name):
    sleeve_piece = tube(f"{name}_piece", d=81.2, length=100, bore=76.2)
    sleeve_piece = s3d.transform(sleeve_piece, z=2.79)
    return s3d.group(name, sleeve_piece)


def inner_sleeve_carriage_body(name):
    sleeve_piece = tube(f"{name}_piece", d=62, length=100, bore=60)
    sleeve_piece = s3d.transform(sleeve_piece, z=2.41)
    return s3d.group(name, sleeve_piece)


def retaining_washer(name, outer_d=81.2, bore_d=29, inner_d=72.64, shoulder_d=77.26):
    lower = s3d.at(s3d.tube("lower", shoulder_d, inner_d, 5), z=-3)
    upper = s3d.at(s3d.tube("upper", outer_d, bore_d, 1), z=2)
    s3d.join(lower, upper)
    return lower


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def clamp_block(name, width=42.15, depth=39, height=20, bore_d=29):
    profile = s3d.poly(
        [
            (8.37, depth / 2),
            (-8.37, depth / 2),
            (-8.37, 14.5),
            (-12.8, 17.0),
            (-width / 2, 2.6),
            (-16.8, 0),
            (-width / 2, -2.6),
            (-12.8, -17.0),
            (-8.37, -14.5),
            (-8.37, -depth / 2),
            (8.37, -depth / 2),
            (8.37, -14.5),
            (12.8, -17.0),
            (width / 2, -2.6),
            (16.8, 0),
            (width / 2, 2.6),
            (12.8, 17.0),
            (8.37, 14.5),
        ]
    )
    block = s3d.extrude(name, profile, height, both=True)
    s3d.hole(block, bore_d)
    return block
