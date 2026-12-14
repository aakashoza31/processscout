import math
import sand3d as s3d


def mounting_panel_set():
    support = panel_support_body()
    return s3d.assembly("mounting_panel_set", support)


def panel_support_body():
    left_piece = s3d.transform(
        left_mounting_panel("panel_support_left_mounting_panel"), x=0, y=-179, z=59.51, rx=0, ry=90, rz=0
    )
    right_piece = s3d.transform(
        right_mounting_panel("panel_support_right_mounting_panel"), x=0, y=179, z=70.51, rx=0, ry=90, rz=0
    )
    return s3d.group("panel_support", left_piece, right_piece)


def left_mounting_panel(name, width=119.05, height=193, thickness=5):
    half_w = width / 2
    half_h = height / 2
    step = 8
    inset_x = half_w - 24
    outline = s3d.poly(
        [
            (-half_w, -half_h),
            (inset_x, -half_h),
            (inset_x, -half_h + step),
            (half_w, -half_h + step),
            (half_w, half_h - step),
            (inset_x, half_h - step),
            (inset_x, half_h),
            (-half_w, half_h),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, 3.5, on=[(-48, -70), (-48, -25), (-32, -34), (44, -34), (-48, 20), (-48, 26), (-32, 31), (44, 31)])
    return plate


def right_mounting_panel(name, w=119.05, h=193, t=5):
    inset = w * 0.23
    end = 8
    profile = s3d.poly(
        [
            (-w / 2 + inset, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2),
            (-w / 2 + inset, h / 2),
            (-w / 2 + inset, h / 2 - end),
            (-w / 2, h / 2 - end),
            (-w / 2, -h / 2 + end),
            (-w / 2 + inset, -h / 2 + end),
        ]
    )
    panel = s3d.extrude(name, profile, t, both=True)
    d = 4
    holes = [(-44.5, 28), (35.5, 28), (49.5, 19), (-44.5, -37), (35.5, -37), (49.5, -27), (49.5, 70), (49.5, -78)]
    for x, y in holes:
        s3d.hole(panel, d, on=(x, y))
    return panel
