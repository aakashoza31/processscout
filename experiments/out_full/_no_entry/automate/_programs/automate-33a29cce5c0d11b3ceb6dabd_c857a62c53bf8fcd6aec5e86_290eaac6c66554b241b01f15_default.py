import math
import sand3d as s3d


def mounting_bracket():
    upright = upright_body()
    foot = sliding_foot(upright, "foot", x=-165.01, y=-29.5, z=0.02)
    return s3d.assembly("mounting_bracket", upright, foot)


def sliding_foot(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    foot = s3d.at(foot_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", foot, frame, kind="prismatic", range=(0, 80))
    return foot


def upright_body():
    piece = s3d.transform(upright_plate("upright_piece"), x=-0.01, y=-38.5, z=49.04, rx=180, ry=0, rz=0)
    return s3d.group("upright", piece)


def foot_body(name):
    piece = s3d.transform(mounting_foot(f"{name}_piece"), x=165, y=29.5, z=9, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def upright_plate(
    name,
    width=440,
    thickness=18,
    height=98,
    step=18,
    land_width=60,
    pitch=100,
    end_margin=25,
    bore_d=50,
    bore_z=-6.05,
    relief_d=6,
):
    shoulder = height / 2 - step
    half = s3d.at(
        s3d.extrude(name, s3d.rect(width / 2, thickness), height - step, both=True),
        x=width / 4,
        z=-step / 2,
    )
    land_centre = width / 2 - end_margin - land_width / 2 - pitch / 2
    lands = s3d.at(
        s3d.extrude("lands", s3d.rect(land_width, thickness), step),
        on=s3d.grid(2, 1, pitch).move(x=land_centre, z=shoulder),
    )
    half = s3d.join(half, lands)
    half = bore_pair(half, bore_d, land_centre, bore_z, pitch)
    half = bore_pair(half, relief_d, land_centre - land_width / 2, shoulder, pitch)
    half = bore_pair(half, relief_d, land_centre + land_width / 2, shoulder, pitch)
    return s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))


def bore_pair(part, diameter, centre, elevation, pitch):
    frame = s3d.Frame((centre, 0, elevation), normal=(0, 1, 0))
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch, on=frame))


def mounting_foot(name, w=440, t=18, h=95):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    face = s3d.bbox(plate, "+Y")
    s3d.hole(plate, 40, on=[face.move(x=170, z=12.5), face.move(x=-170, z=12.5)])
    notch_width = 60
    notch_height = 18
    cuts = [mounting_notch("notch", notch_width, t, h, notch_height, x) for x in [-165, -65, 65, 165]]
    s3d.cut(plate, cuts)
    return plate


def mounting_notch(name, width, thickness, plate_height, height, x):
    tool = s3d.extrude(name, s3d.rect(width, height), thickness + 2, both=True)
    return s3d.at(tool, x=x, z=-plate_height / 2 + height / 2)
