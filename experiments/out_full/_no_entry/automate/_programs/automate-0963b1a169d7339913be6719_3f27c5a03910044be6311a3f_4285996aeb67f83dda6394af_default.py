import math
import sand3d as s3d


def articulated_linkage():
    root_link = root_link_body()
    branch_link = linkage(root_link, "branch_link", x=-0.03, y=5.02, z=252.83, rx=-90, piece_rx=90)
    lower_link = linkage(
        root_link, "lower_link", x=-0.03, y=-4.98, z=112.83, rx=90, ry=-50, piece_rz=0, piece_x=0, piece_y=-70
    )
    end_link = linkage(branch_link, "end_link", x=-107.25, y=-89.99, z=-10, rx=180, rz=130, piece_rz=130)
    return s3d.assembly("articulated_linkage", root_link, branch_link, lower_link, end_link)


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-53.62, piece_y=-45, piece_rx=-90, piece_rz=-50):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(link_body(name, x=piece_x, y=piece_y, rx=piece_rx, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def root_link_body():
    piece = link_arm("link_arm_1")
    piece = s3d.transform(piece, x=-0.03, y=0.02, z=182.83)
    return s3d.group("root_link", piece)


def link_body(name, x=-53.62, y=-45, rx=-90, rz=-50):
    piece = link_arm(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=-5, rx=rx, rz=rz)
    return s3d.group(name, piece)


def link_arm(name, width=30, depth=30, height=170, end_pitch=140, corner=5, bore=10.5):
    end = end_pitch / 2
    shoulder = 57.47
    neck = 45
    arm = s3d.loft(
        name,
        s3d.station(-end + corner / 10, width, depth, n=4),
        s3d.station(-shoulder, width, depth, n=4),
        s3d.station(neck, width - corner, depth - 4 * corner, n=4),
        s3d.station(end - corner / 10, width - corner / 10, depth - 4 * corner, n=4),
    )
    cap = round_end("upper", width, depth - 4 * corner, end)
    foot = round_end("lower", width, depth, -end)
    arm = s3d.join(arm, cap, foot)
    arm = web_opening(arm, top=30.85, bottom=-42.18, small=3.22, large=19, width=width)
    arm = s3d.hole(arm, bore, on=s3d.Frame((0, -depth / 2, end), (0, -1, 0)))
    arm = s3d.hole(arm, bore, on=s3d.Frame((0, -depth / 2, -end), (0, -1, 0)))
    arm = s3d.hole(arm, width, on=s3d.Frame((0, corner, -end), (0, 1, 0)), depth=2 * corner)
    return arm


def round_end(name, diameter, length, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90, z=z)


def web_opening(arm, top, bottom, small, large, width):
    outline = s3d.poly(
        [
            (-large / 2, bottom),
            s3d.arc(center=(0, bottom), r=large / 2, start=180, end=360),
            (small / 2, top),
            s3d.arc(center=(0, top), r=small / 2, start=0, end=180),
        ]
    )
    tool = s3d.at(s3d.extrude("web opening", outline, width + 2, both=True), rx=90, rz=90)
    return s3d.cut(arm, tool)
