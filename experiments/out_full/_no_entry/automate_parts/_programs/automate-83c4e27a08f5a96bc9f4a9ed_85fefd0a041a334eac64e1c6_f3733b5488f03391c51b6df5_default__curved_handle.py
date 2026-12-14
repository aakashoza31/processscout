import math

import sand3d as s3d


def curved_handle_alone():
    b0 = curved_handle_body()
    return s3d.assembly("curved_handle_alone", b0)


def curved_handle_body():
    return s3d.group(
        "curved_handle_body",
        s3d.transform(curved_handle("curved_handle"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def curved_handle(name, w=75, t=10, h=100, reach=96.06, bar=24, corner=5):
    back = reach / 2
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner), t, both=True)
    plate = s3d.fillet(plate, corner * 0.9, edges="top")
    plate = s3d.at(plate, rx=90, y=back - t / 2)
    arm = curved_arm(name + "_arm", back - t, -back, h, bar, corner)
    return s3d.join(plate, arm)


def curved_arm(name, root, tip, h, width, radius):
    profile = s3d.poly(
        [
            (root, -h / 5),
            s3d.spline(
                [
                    (root, -h / 5),
                    (root - radius, -h / 8),
                    (0, -h / 10),
                    (tip / 2, -h / 25),
                    (tip + radius, h / 6),
                    (tip, h * 0.36),
                ]
            ),
            s3d.spline(
                [
                    (tip, h * 0.36),
                    (tip + radius, h * 0.4),
                    (tip + 2 * radius, h * 0.36),
                    (tip / 2, h * 0.17),
                    (0, h / 10),
                    (root - radius, h / 8),
                    (root, h / 5),
                ]
            ),
            (root, -h / 5),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, width * 2, both=True), rx=90, rz=90)
    half = width / 2
    plan = s3d.poly(
        [
            (-half + radius / 2, tip),
            s3d.spline(
                [
                    (-half + radius / 2, tip),
                    (-half, 0),
                    (-half - radius / 2, root - 2 * radius),
                    (-half - 2 * radius, root),
                ]
            ),
            (half + 2 * radius, root),
            s3d.spline(
                [
                    (half + 2 * radius, root),
                    (half + radius / 2, root - 2 * radius),
                    (half, 0),
                    (half - radius / 2, tip),
                ]
            ),
            (-half + radius / 2, tip),
        ]
    )
    tool = s3d.extrude(name + "_plan", plan, h, both=True)
    arm = s3d.intersect(arm, tool)
    return s3d.fillet(arm, radius, edges="all")
