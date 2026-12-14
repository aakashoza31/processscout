import math
import sand3d as s3d


def perforated_storage_case():
    cover_mount = cover_mount_body()
    drawer_carriage = storage_drawer(cover_mount, "drawer_carriage", x=-55.4, y=-45.38, z=37.34)
    return s3d.assembly("perforated_storage_case", cover_mount, drawer_carriage)


def storage_drawer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slide = s3d.at(drawer_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slide, frame, kind="prismatic", range=(0, 20.3))
    return slide


def cover_mount_body():
    vented_cover_piece = vented_cover("vented_cover")
    vented_cover_piece = s3d.transform(vented_cover_piece, x=0.02, y=0, z=28.84, rx=0, ry=0, rz=0)
    return s3d.group("cover_mount", vented_cover_piece)


def drawer_carriage_body(name):
    piece = inner_tray(f"{name}_piece")
    piece = s3d.transform(piece, x=55.42, y=33.94, z=-27.84, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def vented_cover(name, w=150.24, d=90.77, h=21, wall=3, roof_t=2, corner=7, hole_d=2.5, pitch=10, row_pitch=14):
    roof = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner), 2 * roof_t), z=h / 2 - 2 * roof_t)
    s3d.fillet(roof, roof_t, edges="top")
    recess = s3d.at(
        s3d.extrude("underside", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), roof_t),
        z=h / 2 - 2 * roof_t,
    )
    s3d.cut(roof, recess)
    s3d.hole(roof, hole_d, on=s3d.grid(10, 3, pitch, row_pitch, on=s3d.Frame((0, -wall, h / 2))))
    rear = rear_wall(w, d, h, wall, roof_t, corner)
    s3d.join(roof, rear)
    return roof


def rear_wall(w, d, h, wall, roof_t, corner):
    rim = s3d.at(s3d.extrude("rear", s3d.rect(w, d, r=corner), h - 2 * roof_t), z=-h / 2)
    cavity = s3d.at(
        s3d.extrude("rear_inside", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), h),
        z=-h / 2,
    )
    s3d.cut(rim, cavity)
    trim = s3d.at(s3d.box("trim", w + 2 * wall, 2 * d, 2 * h), y=-d / 2 - corner, z=-h)
    s3d.cut(rim, trim)
    return rim


def inner_tray(name, w=150.24, d=67.87, h=19, wall=3, floor=2, radius=7.1):
    tray = s3d.extrude(name, s3d.rect(w, d, r=radius), h, both=True)
    cavity = s3d.at(
        s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * wall, r=radius - wall), h),
        z=-h / 2 + floor,
    )
    s3d.cut(tray, cavity)
    lower_rail(tray, w - 2 * radius, wall, d, -h / 2 + floor + wall, h, -1)
    tool = s3d.at(s3d.box("front opening", 56, wall * 3, h), x=-19, y=d / 2, z=-0.5)
    s3d.cut(tray, tool)
    tabs(tray, wall, d, h, floor, 2, -55.5, 55)
    tabs(tray, wall, d, h, floor, 3, -33, 43)
    floor_boss(tray, 48.52, 20.74, 8.3, -h / 2 + floor, wall)
    floor_boss(tray, -57.48, -7.46, 8.3, -h / 2 + floor, wall)
    floor_boss(tray, 54.52, -7.46, 8.3, -h / 2 + floor, wall)
    floor_boss(tray, -56.48, 20.74, 8.76, -h / 2 + floor, wall)
    return tray


def tabs(tray, wall, depth, height, floor, width, left, right):
    tab = s3d.box("tab", width, wall, height - floor - wall)
    frames = s3d.grid(
        2,
        1,
        right - left,
        on=s3d.Frame(((left + right) / 2, -depth / 2 + wall / 2, -height / 2 + floor + wall)),
    )
    s3d.join(tray, s3d.at(tab, on=frames))


def lower_rail(tray, length, wall, depth, level, height, side):
    tool = s3d.at(s3d.box("rail relief", length, wall * 3, height), y=side * depth / 2, z=level)
    s3d.cut(tray, tool)


def floor_boss(tray, x, y, diameter, level, height):
    boss = s3d.at(s3d.cylinder("boss", diameter, height), x=x, y=y, z=level)
    s3d.join(tray, boss)
    s3d.hole(tray, 2.5, on=(x, y))
