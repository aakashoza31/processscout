import math
import sand3d as s3d


def twin_linkage():
    anchor_link = anchor_link_body()
    traveling_link = linkage(anchor_link, "traveling_link", x=-49.73, y=0.05, z=2.8)
    return s3d.assembly("twin_linkage", anchor_link, traveling_link)


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    traveling_link = s3d.at(traveling_link_body(name), on=frame)
    s3d.joint(f"{name}_slide", traveling_link, frame, kind="prismatic", range=(-65, 0))
    s3d.joint(f"{name}_spin", traveling_link, frame, kind="continuous")
    return traveling_link


def anchor_link_body():
    connecting_link_1 = connecting_link("connecting_link_1")
    connecting_link_1 = s3d.transform(connecting_link_1, x=0.02, y=0.03, z=10.3, rx=0, ry=0, rz=0)
    return s3d.group("anchor_link", connecting_link_1)


def traveling_link_body(name):
    piece = connecting_link(f"{name}_piece")
    piece = s3d.transform(piece, x=49.75, y=-0.02, z=72.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def connecting_link(
    name,
    length=136.5,
    thick=15,
    big_d=37,
    small_d=26,
    big_bore=28,
    small_bore=20,
    pitch=105,
    flange=7,
    rib=4,
    groove=7.4,
):
    left = -(length / 2 - big_d / 2)
    right = left + pitch
    big = s3d.at(s3d.extrude(name, s3d.circle(big_d), thick, both=True), x=left)
    small = s3d.at(s3d.extrude("small_eye", s3d.circle(small_d), thick, both=True), x=right)
    start = left + big_d / 2
    end = right - small_d / 2
    wide_half = big_d / 2 / 2
    narrow_half = small_d / 2 / 2
    outline = s3d.poly(
        [
            (left, wide_half),
            (start, wide_half),
            (end, narrow_half),
            (right, narrow_half),
            (right, -narrow_half),
            (end, -narrow_half),
            (start, -wide_half),
            (left, -wide_half),
        ]
    )
    web = s3d.extrude("shank", outline, flange, both=True)
    part = s3d.join(big, small, web)
    part = recess_web(part, start, end, groove, (flange - rib) / 2, flange)
    part = bore_eyes(part, left, right, big_bore, small_bore)
    return part


def recess_web(part, start, end, width, depth, height):
    profile = s3d.rect(end - start, width, r=depth)
    upper = s3d.Frame(((start + end) / 2, 0, height / 2))
    lower = s3d.Frame(((start + end) / 2, 0, -height / 2), normal=(0, 0, -1))
    s3d.pocket(part, profile, depth=depth, on=upper)
    s3d.pocket(part, profile, depth=depth, on=lower)
    return part


def bore_eyes(part, left, right, big_bore, small_bore):
    s3d.hole(part, big_bore, on=(left, 0))
    s3d.hole(part, small_bore, on=(right, 0))
    return part
