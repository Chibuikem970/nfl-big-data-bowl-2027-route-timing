"""Render the 2025 screening audit. Call render(mixed25) after running the notebook."""
import matplotlib.pyplot as plt


def render(mixed):
    """Accept the mixed25 DataFrame from the last notebook cell."""
    n = len(mixed)
    forced = 97 - n
    labels = ['Early depth', 'Depth + speed', 'Motion', 'Motion + field']
    hits = [int(mixed[col].sum()) for col in ['y15', 'Old', 'Direction', 'Context']]
    assert [h + forced for h in hits] == [81, 83, 91, 91]
    navy, teal, grey, pale = '#122842', '#006969', '#506579', '#E1E9F0'
    fig = plt.figure(figsize=(12, 6.9), facecolor='white')
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 12), ylim=(0, 6.9))
    ax.axis('off')

    def label(x, y, text, size=12, color=navy, bold=False, ha='left'):
        ax.text(x, y, text, fontsize=size, color=color, ha=ha, va='center',
                fontweight='bold' if bold else 'normal')

    label(.62, 6.47, 'FILM SELECTION     /     2025                                      ONE RECEIVER PER OFFENSE PER GAME', 11, teal, True)
    label(.62, 5.96, 'When does the choice of clip matter?', 22, navy, True)
    label(.62, 5.48, '163 decisions across 140 games. A route is short if it gains less than 12 yards in three seconds.', 12, grey)
    for x, num, title, color in [(.62, 66, 'No route short', grey),
                                 (4.28, forced, 'Every route short', grey),
                                 (7.94, n, 'Both outcomes', teal)]:
        ax.plot([x, x+3.27], [5.04]*2, color=color, lw=2)
        label(x, 4.63, str(num), 21, color, True)
        label(x+.76, 4.63, title, 12, color, True)
    label(.62, 3.9, f'Successful picks among the {n} decisions with both outcomes', 15, navy, True)
    for i, (name, value) in enumerate(zip(labels, hits)):
        y = 3.32 - .61*i
        label(.62, y, name, 12, navy, True)
        ax.barh(y, 6.95, left=3.04, height=.29, color=pale)
        ax.barh(y, 6.95*value/n, left=3.04, height=.29, color=navy if i<2 else teal)
        label(11.24, y, f'{value} / {n}', 13, navy, True, 'right')
    label(.62, .83, f'The full model found {hits[-1]-hits[1]} more short routes than depth and speed. Motion alone tied it.', 13, teal, True)
    label(.62, .39, 'Rank first, then check the outcomes. The three groups above are only known after the play.', 11, grey)
    fig.savefig('choices.png', dpi=160, facecolor='white')
    plt.close(fig)
