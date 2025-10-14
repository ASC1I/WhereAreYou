library(ggplot2)
library(sqldf)
library(dplyr)


path <- "C:/Users/micha/OneDrive/Documents/Rutgers 2024-2025/cs520/Project1_Efficiency.csv"
efficiency <- read.csv(path)
colnames(efficiency) <- c("size", "b_size", "b_time", "a1_size", "a1_time", "a2_size", "a2_time")
efficiency_avg <- sqldf("SELECT size, AVG(b_size) as b_size, Round(AVG(b_time),5) as b_time, AVG(a1_size) as a1_size, ROUND(AVG(a1_time),5) as a1_time, 
                                      AVG(a2_size) as a2_size, ROUND(AVG(a2_time),5) as a2_time
                        FROM efficiency
                        GROUP BY size")

efficiency_avg$a1_time[7] <- NA
ggplot(efficiency_avg, aes(x = size)) + 
  geom_line(aes(y = b_time, color = "Baseline"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = b_time, color = "Baseline")) +
  geom_line(aes(y = a1_time, color = "A* with 1x multiplier"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = a1_time, color = "A* with 1x multiplier")) +
  geom_line(aes(y = a2_time, color = "A* with 2x multiplier"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = a2_time, color = "A* with 2x multiplier")) +
  labs(y = "Time (seconds)", x = "Ship Size", title = "Avg Time to Solve Ship") +
  scale_color_manual(
    name = "Algorithm",
    values = c("Baseline" = "darkgreen", "A* with 1x multiplier" = "red", "A* with 2x multiplier" = "steelblue")
  ) +
  geom_text(aes(y = b_time, label = b_time), nudge_y = - 1.2, size = 4, color = "darkgreen", fontface = "bold") +
  geom_text(aes(y = a1_time, label = a1_time), nudge_y = 1.2, size = 4, color = "red", fontface = "bold") +
  geom_text(aes(y = a2_time, label = a2_time), nudge_y = 2.6, size = 4, color = "steelblue", fontface = "bold") +
  theme_bw() +
  theme(
    legend.position = c(0.12, 0.8),
    legend.justification = c(0, 1),
    legend.background = element_rect(
      color = "black",    # Border color
      size = 0.5,         # Border line width
      fill = "white"      # Background color (optional)
    )
  )


ggplot(efficiency_avg, aes(x = size)) + 
  geom_line(aes(y = b_size, color = "Baseline"), size = 1) + 
  geom_point(aes(y = b_size, color = "Baseline")) +
  geom_line(aes(y = a1_size, color = "A* with 1x multiplier"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = a1_size, color = "A* with 1x multiplier")) +
  geom_line(aes(y = a2_size, color = "A* with 2x multiplier"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = a2_size, color = "A* with 2x multiplier")) +
  labs(y = "# of Steps", x = "Ship Size", title = "Avg Number of Steps to Solve Ship") +
  scale_color_manual(
    name = "Algorithm",
    values = c("Baseline" = "darkgreen", "A* with 1x multiplier" = "red", "A* with 2x multiplier" = "steelblue")
  ) +
  geom_text(aes(y = b_size, label = b_size), nudge_y = 1.5, size = 4, color = "darkgreen", fontface = "bold") +
  geom_text(aes(y = a1_size, label = a1_size), nudge_y = -1.5, size = 4, color = "red", fontface = "bold") +
  geom_text(aes(y = a2_size, label = a2_size), nudge_y = 1.5, size = 4, color = "steelblue", fontface = "bold") +
  theme_bw() +
  theme(
    legend.position = c(0.12, 0.8),
    legend.justification = c(0, 1),
    legend.background = element_rect(
      color = "black",    # Border color
      size = 0.5,         # Border line width
      fill = "white"      # Background color (optional)
    )
  )


p1 <- "C:/Users/micha/OneDrive/Documents/Rutgers 2024-2025/cs520/efficiency_benchmark.csv"
edata <- read.csv(p1)
edata_avg <- sqldf("SELECT size, AVG(emoves) as emoves, Round(AVG(etime),5) as etime, AVG(bmoves) as bmoves, ROUND(AVG(btime),5) as btime
                        FROM edata
                        GROUP BY size")

ggplot(edata_avg, aes(x = size)) + 
  geom_line(aes(y = btime, color = "Baseline"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = btime, color = "Baseline")) +
  geom_line(aes(y = etime, color = "Efficiency"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = etime, color = "Efficiency")) +
  labs(y = "Time (seconds)", x = "Ship Size", title = "Avg Time to Solve Ship") +
  scale_color_manual(
    name = "Algorithm",
    values = c("Baseline" = "red", "Efficiency" = "steelblue")
  ) +
  geom_text(aes(y = etime, label = etime), nudge_y = - .03, size = 4, color = "steelblue", fontface = "bold") +
  geom_text(aes(y = btime, label = btime), nudge_y = .03, size = 4, color = "red", fontface = "bold") +
  theme_bw() +
  theme(
    legend.position = c(0.2, 0.8),
    legend.justification = c(0, 1),
    legend.background = element_rect(
      color = "black",    # Border color
      size = 0.5,         # Border line width
      fill = "white"      # Background color (optional)
    )
  )


ggplot(edata_avg, aes(x = size)) + 
  geom_line(aes(y = bmoves, color = "Baseline"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = bmoves, color = "Baseline")) +
  geom_line(aes(y = emoves, color = "Efficiency"), size = 1, alpha = 0.5) + 
  geom_point(aes(y = emoves, color = "Efficiency")) +
  labs(y = "# of Steps", x = "Ship Size", title = "Avg Steps to Solve Ship") +
  scale_color_manual(
    name = "Algorithm",
    values = c("Baseline" = "red", "Efficiency" = "steelblue")
  ) +
  geom_text(aes(y = emoves, label = emoves), nudge_y = - 150, size = 4, color = "steelblue", fontface = "bold") +
  geom_text(aes(y = bmoves, label = bmoves), nudge_y = 150, size = 4, color = "red", fontface = "bold") +
  theme_bw() +
  theme(
    legend.position = c(0.2, 0.8),
    legend.justification = c(0, 1),
    legend.background = element_rect(
      color = "black",    # Border color
      size = 0.5,         # Border line width
      fill = "white"      # Background color (optional)
    )
  )





