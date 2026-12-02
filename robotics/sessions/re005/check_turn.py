def check_turn(readings, target, tolerance, deadline):
    """Classify timestamped position readings from a simulated turn."""
    for elapsed, position in readings:
        if elapsed > deadline:
            return "超时"
        if abs(target - position) <= tolerance:
            return "到位"
        if elapsed == deadline:
            return "超时"

    return "等待反馈"


if __name__ == "__main__":
    reached = [(0.0, 0), (0.3, 60), (0.5, 89)]
    blocked = [(0.0, 0), (0.3, 60), (1.0, 60)]

    print("第一组:", check_turn(reached, target=90, tolerance=2, deadline=1.0))
    print("第二组:", check_turn(blocked, target=90, tolerance=2, deadline=1.0))
