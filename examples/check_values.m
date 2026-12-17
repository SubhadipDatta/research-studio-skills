% Synthetic data, no paid toolbox required by the calculation.
x = [1 2 NaN 6];
valid = x(~isnan(x));
assert(numel(valid) == 3);
assert(mean(valid) == 3);
plot(1:numel(x), x, 'o');
xlabel('Site');
ylabel('Synthetic value');
title('Site 3 has no observation');
