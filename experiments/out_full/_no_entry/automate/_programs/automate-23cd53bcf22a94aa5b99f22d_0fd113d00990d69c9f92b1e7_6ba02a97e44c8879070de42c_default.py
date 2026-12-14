import sand3d as s3d


def hinged_box():
    base = base_body()
    lid = spinning_lid(base, "lid", x=-0.02, y=63.62, z=79.01, ry=-90)
    return s3d.assembly("hinged_box", base, lid, lid=lid)


def spinning_lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid = s3d.at(lid_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lid, frame, kind="continuous")
    return lid


def base_body():
    piece = s3d.transform(box_base("base_piece"), x=-0.02, y=-6.38, z=39.51, rx=0, ry=0, rz=0)
    return s3d.group("base", piece)


def lid_body(name):
    piece = s3d.transform(box_lid(f"{name}_piece"), x=54.36, y=-45.11, z=0, rx=0, ry=90, rz=42.58)
    return s3d.group(name, piece)


def box_lid(name):
    return s3d.extrude(name, s3d.rect(230.0, 140.0), 19.0, both=True)


def box_base(name, w=230, d=140, h=79):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return s3d.shell(block, 19, open="top")
