import math
import sand3d as s3d


def covered_tray():
    tray = tray_body()
    cover = tray_cover(tray, "cover", x=48.9, y=-98.1, z=10, ry=-75.96)
    return s3d.assembly("covered_tray", tray, cover, cover=cover)


def tray_cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover = s3d.at(cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cover, frame, kind="continuous")
    return cover


def tray_body():
    open_tray_piece = open_tray("tray_piece")
    open_tray_piece = s3d.transform(open_tray_piece, x=-11.1, y=1.9, z=45)
    return s3d.group("tray", open_tray_piece)


def cover_body(name):
    flexible_cover_piece = flexible_cover(f"{name}_piece")
    flexible_cover_piece = s3d.transform(flexible_cover_piece, x=45.57, y=92.6, z=61.75, rx=0, ry=90, rz=-23.58)
    return s3d.group(name, flexible_cover_piece)


def flexible_cover(name, width=123.5, length=206.2, thickness=9.47):
    half = length / 2
    bottom_z = -thickness / 2
    top_z = bottom_z + 3
    plan = [(-half, width), (half, width)]
    top = [
        (-half, top_z),
        (-half * 0.72, top_z + 2),
        (-half * 0.46, top_z + 4),
        (-half * 0.22, top_z + 5.5),
        (0, top_z + 6.47),
        (half * 0.24, top_z + 5),
        (half * 0.55, top_z + 3),
        (half, top_z + 3),
    ]
    bottom = [(-half, bottom_z), (half, bottom_z)]
    cover = s3d.body(name, plan, top, bottom)
    groove = s3d.at(s3d.box("groove", width * 0.10, length, thickness), x=width * 0.22, z=top_z + 0.8)
    groove2 = s3d.transform(s3d.copy(groove), mirror="x")
    s3d.cut(cover, groove, groove2)
    return cover


def open_tray(name, w=120, d=200, h=90, t=1.5, slope=0.25):
    tray = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    tray = s3d.shell(tray, t, open="top bottom")
    return trim_rim(tray, w, d, h, slope)


def trim_rim(tray, w, d, h, slope):
    rim_height = h / 2 - slope * (w + d) / 2
    plane = s3d.Frame(origin=(0, 0, rim_height), normal=(slope, -slope, 1))
    return s3d.split(tray, plane, keep="below")
