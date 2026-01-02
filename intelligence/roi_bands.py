def roi_band(roi):
    if roi < -40:
        return "High Loss"
    elif roi < 0:
        return "Moderate Loss"
    elif roi < 20:
        return "Break-even"
    elif roi < 60:
        return "Profitable"
    else:
        return "Blockbuster"
