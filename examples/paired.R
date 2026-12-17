# Run with Rscript paired.R output.pdf in an authorized working directory.
args <- commandArgs(trailingOnly = TRUE)
stopifnot(length(args) == 1, !file.exists(args[1]))
x <- c(1, 2, NA_real_, 6)
cl <- parallel::makeCluster(2)
parts <- tryCatch(
  parallel::parLapply(cl, split(x, c(1, 1, 2, 2)), function(y)
    c(sum(y, na.rm = TRUE), sum(!is.na(y)))),
  finally = parallel::stopCluster(cl)
)
totals <- Reduce("+", parts)
stopifnot(totals[1] / totals[2] == mean(x, na.rm = TRUE), totals[2] == 3)
pdf(args[1], width = 6, height = 4)
plot(seq_along(x), x, pch = 19, col = "#14656e", xlab = "Site", ylab = "Synthetic value",
     main = "Site 3 has no observation", xaxt = "n")
axis(1, at = seq_along(x))
abline(h = mean(x, na.rm = TRUE), lty = 2)
invisible(dev.off())
cat("n = 3, mean = 3, serial and parallel agree\n")
