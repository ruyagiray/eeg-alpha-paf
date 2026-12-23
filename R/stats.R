library(tidyverse)
d <- read_csv("results/alpha_features.csv")
w <- d |> 
  select(subject, condition, alpha_rel, paf_cog) |>
  pivot_wider(names_from = condition, values_from = c(alpha_rel, paf_cog))
wilcox.test(w$alpha_rel_eyes_closed, w$alpha_rel_eyes_open, paired = TRUE)
cor.test(w$paf_cog_eyes_open, w$paf_cog_eyes_closed, method = "spearman")
p <- d |>
  mutate(condition = factor(condition, c("eyes_open", "eyes_closed"))) |>
  ggplot(aes(condition, alpha_rel, group = subject)) +
  geom_line(alpha = 0.4) + geom_point() +
  labs(x = NULL, y = "Relative alpha power (%)") +
  theme_classic()
ggsave("figures/paired_alpha.png", p, width = 4, height = 4, dpi = 150)
p