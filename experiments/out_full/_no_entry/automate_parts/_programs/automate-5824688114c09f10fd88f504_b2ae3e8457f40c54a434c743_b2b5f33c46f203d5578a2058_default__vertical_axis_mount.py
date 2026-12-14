import math

import sand3d as s3d


def vertical_axis_mount_alone():
    b0 = vertical_axis_mount_body()
    return s3d.assembly("vertical_axis_mount_alone", b0)


def vertical_axis_mount_body():
    return s3d.group(
        "vertical_axis_mount_body",
        s3d.transform(
            vertical_axis_mount("vertical_axis_mount"), x=0, y=0, z=37.5, rx=0, ry=0, rz=0
        ),
    )


def vertical_axis_mount(name, w=55, d=102.5, h=75, t=5, bore=30, fixing=5.5, tab_x=6.23, pitch=31):
    rear = -d / 2 + 4 * t
    front = d / 2
    length = front - rear
    part = s3d.at(s3d.extrude(name, s3d.rect(w, length, r=t), h, both=True), y=(front + rear) / 2)
    part = hollow_under_top(part, w - 2 * t, length, h - t, rear + t, h)
    part = trim_cheeks(part, w, rear + t, front, h, t)
    part = tab_root(part, tab_x, t, -d / 2, rear, h)
    part = top_openings(part, bore, fixing, pitch, front - bore / 2 - 2.5 * t, h / 2, t, rear)
    part = rear_fixings(part, fixing, rear + t / 2, -t - t * 0.15, t)
    part = tab_fixings(part, fixing, tab_x, -d / 2 + 2 * t, h / 2 - 2 * t)
    return part


def hollow_under_top(part, width, length, depth, rear, height):
    tool = s3d.at(s3d.box("interior", width, length, depth), y=rear + length / 2, z=-height / 2)
    return s3d.cut(part, tool)


def trim_cheeks(part, width, rear, front, height, t):
    outline = s3d.poly([(rear, -height / 2), (front, height / 2 - t), (front, -height / 2)])
    tool = s3d.at(s3d.extrude("below slope", outline, width, both=True), rx=90, rz=90)
    return s3d.cut(part, tool)


def tab_root(part, x, t, bottom, rear, height):
    left = x - t / 2
    right = x + t / 2
    profile = s3d.poly(
        [
            (left, bottom),
            (right, bottom),
            (right, rear - t),
            s3d.arc(center=(right + t, rear - t), r=t, start=180, end=90),
            (left, rear),
        ]
    )
    return s3d.join(part, s3d.extrude("mounting tab", profile, height, both=True))


def top_openings(part, bore, fixing, pitch, cy, top, t, rear):
    s3d.hole(part, bore, on=s3d.Frame((0, cy, top)), depth=t)
    s3d.hole(part, fixing, on=s3d.grid(2, 2, pitch, pitch, on=s3d.Frame((0, cy, top))), depth=t)
    s3d.pocket(part, s3d.rect(bore, 3 * t, r=t), depth=t, on=s3d.Frame((0, rear + 4.5 * t, top)))
    return part


def rear_fixings(part, diameter, y, x, t):
    frame = s3d.Frame((x, y, -t / 2), normal=(0, 1, 0))
    return s3d.hole(part, diameter, on=s3d.grid(1, 3, 0, 4 * t, on=frame))


def tab_fixings(part, diameter, x, y, pitch):
    frame = s3d.Frame((x, y, 0), normal=(1, 0, 0))
    return s3d.hole(part, diameter, on=s3d.grid(1, 2, 0, 2 * pitch, on=frame))
