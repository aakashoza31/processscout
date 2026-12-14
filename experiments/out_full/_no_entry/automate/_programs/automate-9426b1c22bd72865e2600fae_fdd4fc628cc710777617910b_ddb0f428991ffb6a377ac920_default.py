import sand3d as s3d


def four_link_linkage():
    center_link = center_link_body()
    left_link = connecting_link(center_link, "left_link", x=-11.55, z=6.65, rx=90)
    right_link = connecting_link(center_link, "right_link", x=0.95, z=6.65, rx=-90, ry=-6.2, rz=180)
    end_link = spinning_link(right_link, "end_link", x=-12.5, rx=180, rz=-130.48)
    return s3d.assembly("four_link_linkage", center_link, left_link, right_link, end_link)


def connecting_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_link = s3d.at(link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", left_link, frame, kind="continuous")
    return left_link


def spinning_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    end_link = s3d.at(end_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", end_link, frame, kind="continuous")
    return end_link


def center_link_body():
    piece = s3d.transform(link_plate("link_plate_2"), x=-5.3, y=-0.5, z=6.65)
    return s3d.group("center_link", piece)


def link_body(name):
    piece = s3d.transform(pivot_link_plate(f"{name}_piece"), x=-6.25, y=0, z=-0.5, rx=90)
    return s3d.group(name, piece)


def end_link_body(name):
    piece = s3d.transform(link_plate(f"{name}_piece"), x=6.25, y=0, z=-0.5, rx=90)
    return s3d.group(name, piece)


def link_plate(name, length=20, thickness=1, height=7.5, bore_d=3.5, spacing=12.5):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness)
    plate = s3d.at(plate, rx=90, y=thickness / 2)
    face = plate.face("+Y")
    s3d.hole(plate, bore_d, on=[face.move(x=-spacing / 2), face.move(x=spacing / 2)])
    return plate


def pivot_link_plate(name, length=20, thickness=1, height=7.5, bore_d=3.5, spacing=12.5):
    plate = s3d.transform(s3d.extrude(name, s3d.rect(length, height), thickness, both=True), rx=90)
    frames = [
        s3d.Frame((-spacing / 2, 0, 0), normal=(0, 1, 0)),
        s3d.Frame((spacing / 2, 0, 0), normal=(0, 1, 0)),
    ]
    s3d.hole(plate, bore_d, on=frames)
    return plate
