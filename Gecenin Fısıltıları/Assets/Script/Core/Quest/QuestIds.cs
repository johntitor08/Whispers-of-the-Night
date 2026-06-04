/// <summary>
/// Canonical quest identifiers.
/// Origin quests use the q_{prefix}{NN}_{slug} scheme.
/// Mainline Ashenveil quests (q01–q11) keep their existing q{NN}_{slug} ids by design.
/// </summary>
public static class QuestIds
{
    // Origin quests
    public const string Q_SG01 = "q_sg01_the_debt_that_breathes"; // Sinned Guardian
    public const string Q_BA01 = "q_ba01_the_reversal_clause";    // Bound Archivist
    public const string Q_FE01 = "q_fe01_the_originating_record"; // Foreign Echo
}
