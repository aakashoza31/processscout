import sand3d as s3d


def eccentric_slider():
    frame_ = frame_body()
    sliding_bar = slider(frame_, "sliding_bar", x=-55, y=5, z=240)
    cam = spinning_cam(frame_, "cam", y=10, z=120, rx=-90)
    return s3d.assembly("eccentric_slider", frame_, sliding_bar, cam)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide = s3d.at(sliding_bar_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slide, frame, kind="prismatic", range=(-156.9, 73.1))
    return slide


def spinning_cam(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spin = s3d.at(cam_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spin, frame, kind="continuous")
    return spin


def frame_body():
    guide_plate_piece = guide_plate("guide_plate_piece")
    return s3d.group("frame", s3d.transform(guide_plate_piece, x=0, y=0, z=120, rx=0, ry=0, rz=0))


def sliding_bar_body(name):
    piece = slide_bar(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=55, y=-5, z=-78.05, rx=0, ry=0, rz=0))


def cam_body(name):
    piece = eccentric_cam(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=1.92, y=-11.76, z=-7.5, rx=90, ry=0, rz=-29.26))


def guide_plate(name, w=120, d=20, h=240):
    t = d / 4
    web = s3d.at(s3d.extrude("web", s3d.rect(w, t), h, both=True), y=-d / 2 + t / 2)
    rail_profile = s3d.poly([(-w / 2, -d / 2), (-w / 2 + t, -d / 2), (-w / 2 + t, d / 2 - t), (-w / 2, d / 2 - t)])
    rail = s3d.extrude("rail", rail_profile, h, both=True)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    s3d.join(web, rail, twin)
    s3d.hole(web, 10, on=s3d.Frame(normal=(0, 1, 0)))
    return s3d.transform(web, mirror="y")


def slide_bar(name):
    return s3d.extrude(name, s3d.rect(110.0, 10.0), 10.0, both=True)


def eccentric_cam(name, w=50.28, t=15, h=63.76, shaft_d=10, shaft_l=7, shaft_x=-7.42, shaft_z=-9.32):
    plate_t = t - shaft_l
    outline = cam_outline(w * 0.90, h * 0.94)
    plate = s3d.at(s3d.extrude(name, outline, plate_t, both=True), rx=90, y=-shaft_l / 2)
    shaft = s3d.at(s3d.cylinder(name + "_shaft", shaft_d, shaft_l), rx=90, x=shaft_x, y=t / 2, z=shaft_z)
    return s3d.join(plate, shaft)


def cam_outline(w, h):
    return s3d.spline(
        [
            (-w * 0.06, -h * 0.50),
            (-w * 0.38, -h * 0.39),
            (-w * 0.50, -h * 0.08),
            (-w * 0.42, h * 0.28),
            (-w * 0.20, h * 0.49),
            (w * 0.10, h * 0.43),
            (w * 0.39, h * 0.15),
            (w * 0.49, -h * 0.15),
            (w * 0.27, -h * 0.42),
        ],
        closed=True,
    )
