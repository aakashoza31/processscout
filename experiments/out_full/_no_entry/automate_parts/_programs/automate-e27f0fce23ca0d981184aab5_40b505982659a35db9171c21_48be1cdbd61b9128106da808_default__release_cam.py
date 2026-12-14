import math

import sand3d as s3d


def release_cam_alone():
    b0 = release_cam_body()
    return s3d.assembly("release_cam_alone", b0)


def release_cam_body():
    return s3d.group(
        "release_cam_body",
        s3d.transform(release_cam("release_cam"), x=0, y=0, z=17.79, rx=0, ry=0, rz=0),
    )


def release_cam(
    name,
    thickness=10,
    width=15,
    height=35.58,
    bore_d=5,
    heel_z=-10.29,
    nose_y=0.18,
    nose_z=13.45,
    nose_d=8.69,
):
    r = width / 2
    profile = cam_outline(r, heel_z, nose_y, nose_z, nose_d / 2, height / 2)
    cam = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90, rz=90)
    return pivot_bore(cam, bore_d, thickness, heel_z)


def cam_outline(r, heel_z, nose_y, nose_z, nose_r, top):
    # Silhouette stations describe the shallow curved cam flanks.
    return s3d.poly(
        [
            (-r, heel_z),
            s3d.arc(center=(0, heel_z), r=r, start=180, end=360),
            s3d.spline([(r, heel_z), (r * 0.87, 0), (r * 0.55, nose_z * 0.65), (nose_y, top)]),
            s3d.arc(center=(nose_y, nose_z), r=nose_r, start=90, end=195),
            s3d.spline(
                [
                    (nose_y - nose_r * 0.966, nose_z - nose_r * 0.259),
                    (-r * 0.59, nose_z * 0.65),
                    (-r * 0.82, 0),
                    (-r, heel_z),
                ]
            ),
        ]
    )


def pivot_bore(cam, diameter, thickness, z):
    return s3d.hole(cam, diameter, on=s3d.Frame((thickness / 2, 0, z), normal=(1, 0, 0)))
