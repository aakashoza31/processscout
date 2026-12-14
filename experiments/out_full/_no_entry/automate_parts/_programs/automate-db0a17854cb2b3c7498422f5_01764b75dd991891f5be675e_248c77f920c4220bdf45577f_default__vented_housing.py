import math

import sand3d as s3d


def vented_housing_alone():
    b0 = vented_housing_body()
    return s3d.assembly("vented_housing_alone", b0)


def vented_housing_body():
    return s3d.group(
        "vented_housing_body",
        s3d.transform(vented_housing("vented_housing"), x=0, y=0, z=15.01, rx=0, ry=0, rz=0),
    )


def vented_housing(name, w=44, d=59, h=30, t=2, vent_pitch=2.25, vent_h=1, rim_h=5):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = s3d.pocket(body, s3d.rect(w - 2 * t, d - 2 * t), depth=h - t, on=body.face("top"))
    body = bottom_reliefs(body, w, d, h, t)
    body = vent_banks(body, w, d, h, t, vent_pitch, vent_h)
    body = retaining_rim(body, w, d, h, t, rim_h)
    return body


def bottom_reliefs(body, w, d, h, t):
    frames = s3d.grid(1, 3, 0, 20.5, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))
    return s3d.pocket(body, s3d.rect(w - 2 * t, 14), depth=t / 2, on=frames)


def vent_banks(body, w, d, h, t, pitch, slot_h):
    bank = (w - 5 * t) / 2
    front = s3d.Frame((0, -d / 2, -h / 2 + 4.5), normal=(0, -1, 0))
    back = s3d.Frame((0, d / 2, -h / 2 + 4.5), normal=(0, 1, 0))
    body = s3d.pocket(
        body,
        s3d.rect(bank, slot_h),
        depth=t,
        on=s3d.grid(2, 8, bank + t, pitch, on=front.move(y=pitch * 7 / 2)),
    )
    body = s3d.pocket(
        body,
        s3d.rect(bank, slot_h),
        depth=t,
        on=s3d.grid(2, 4, bank + t, pitch, on=back.move(y=pitch * 3 / 2)),
    )
    upper = back.move(y=pitch * 5.5)
    body = s3d.pocket(
        body, s3d.rect(12, slot_h), depth=t, on=s3d.grid(1, 4, 0, pitch, on=upper.move(x=12))
    )
    body = s3d.pocket(
        body, s3d.rect(8, slot_h), depth=t, on=s3d.grid(1, 4, 0, pitch, on=upper.move(x=-14))
    )
    return s3d.pocket(
        body, s3d.rect(12, 8, r=t), depth=t, on=s3d.Frame((2, d / 2, 3), normal=(0, 1, 0))
    )


def retaining_rim(body, w, d, h, t, rim_h):
    rim = s3d.at(
        s3d.extrude("retaining rim", s3d.rect(w - 2 * t, d - 2 * t), rim_h), z=h / 2 - t - rim_h
    )
    tool = s3d.at(
        s3d.extrude(
            "rim opening",
            s3d.rect(w - 2 * t, d - 2 * t),
            rim_h,
            taper=math.degrees(math.atan(t / rim_h)),
        ),
        z=h / 2 - t - rim_h,
    )
    rim = s3d.cut(rim, tool)
    return s3d.join(body, rim)
