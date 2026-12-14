import sand3d as s3d


def spring_compressor():
    base = base_body()
    platen = upper_platen(base, "platen", z=5)
    return s3d.assembly("spring_compressor", base, platen)


def upper_platen(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    platen = s3d.at(platen_body(name), on=frame)
    s3d.joint(f"{name}_slide", platen, frame, kind="prismatic", range=(-22.2, 0))
    return platen


def base_body():
    spring_piece = s3d.transform(spring("spring"), x=0, y=0, z=13.59, rx=0, ry=0, rz=0)
    plate_2 = s3d.transform(plate("plate_2"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0)
    return s3d.group("base", spring_piece, plate_2)


def platen_body(name):
    piece = s3d.transform(plate(f"{name}_piece"), x=0, y=0, z=19.69, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def plate(name):
    return s3d.extrude(name, s3d.rect(20.0, 20.0), 5.0, both=True)


def spring(name, diameter=11, height=18.18, wire_d=1, turns=4):
    path_height = height - wire_d
    coil = s3d.wire(name, s3d.helix(diameter - wire_d, path_height / turns, path_height), wire_d)
    return s3d.transform(coil, z=-path_height / 2)
