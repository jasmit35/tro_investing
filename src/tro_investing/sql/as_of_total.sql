\o as_of_total.out
\pset title 'Balances as of 01/31/2000'
\pset footer off

select sum(amount) as balance
from tro.invest_trans t
where transaction_date <= '2000-01-31'
;

\o
