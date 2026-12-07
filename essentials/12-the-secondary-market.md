# Chapter 12: The Secondary Market

> **In one line:** Existing securities trade between investors through broker-dealers acting as agent or principal, on exchanges or OTC, under the 1934 Act — and the customer controls execution through the order type.

## The big ideas

1. **Capacity sets the pay** — agent earns a commission, principal a markup/markdown; never both on one trade.
2. **Customers trade at the dealer's worse side** — buy at the ask, sell at the bid; the spread is the dealer's profit.
3. **Where the security is listed vs. where it trades** — this defines the first, second, third and fourth markets.
4. **The 1934 Act governs trading after issuance** — it created the SEC and regulates firms, exchanges, insiders, reporting and margin.
5. **Order type trades certainty of fill for certainty of price** — market guarantees execution, limit guarantees price; stops only trigger.

## Must-know facts

### Capacity and markups
| | Agent (broker) | Principal (dealer) |
|---|---|---|
| Trades | For the customer | From own inventory |
| Paid by | Commission | Markup / markdown |
| Risk | None | Market risk |

- **Capacity** — always disclosed on the confirmation.
- **5% policy** — a guideline, not a cap; applies to secondary trades, not to new issues or mutual funds.
- **Proceeds transaction** — sell-and-buy with the proceeds counts as one trade for markup purposes.

### Participants
- **Introducing firm** — handles customers but holds no assets. **Clearing (carrying) firm** — holds customer assets, settles, sends confirms/statements. **Prime broker** — custody, clearing and financing for hedge funds that trade through several executing brokers.
- **Market maker** — dealer quoting a two-sided market; an issuer may not pay it to quote (Rule 5250).
- **DTCC** — NSCC clears and nets trades; DTC holds securities in book-entry form. **OCC** — issues and guarantees listed options.

### Quotes
- **Bid** — dealer buys; customer sells. **Ask (offer)** — dealer sells; customer buys.
- **Size** — round lots of 100: "6 × 3" = bid for 600, offer 300.
- **NBBO / inside market** — highest bid and lowest ask anywhere; basis of best execution.
- **Firm quote** — must be honored for displayed size; refusing = **backing away**. **Nominal** — informational only.

### Markets and venues
| Market | What trades | Where |
|---|---|---|
| First | Listed | On the exchange (physical/auction) |
| Second | Unlisted | OTC (dealer network) |
| Third | Listed | OTC by non-members |
| Fourth | Large blocks | Institution-to-institution, no BD (ECNs) |

- **NYSE** — auction market; **DMM** keeps a fair and orderly market and sets opening/closing prices.
- **Nasdaq** — electronic exchange with competing market makers (no DMM). **OTC Markets** — unlisted stocks (OTCQX, OTCQB, Pink). Corporate bond trades report to **TRACE**.
- **Cboe** — largest options exchange.
- **Circuit breakers** (S&P 500 vs. prior close) — 7% and 13%: 15-minute halt, only before 3:25 pm; 20%: closed for the day.

### Securities Exchange Act of 1934
- **Created the SEC**; registers BDs, exchanges, SROs; requires 10-K (annual), 10-Q (quarterly), 8-K (material events).
- **Insiders** — report their trades and return short-swing (6-month) profits.
- **Rule 10b-5** — anti-fraud for any security; basis of insider trading cases.
- **Fed sets margin** — Regulation T (50%).
- **Rule 10b-18** — safe harbor for an issuer's buybacks (limits on timing, price, volume).
- **Short sales** — must be marked short, and shares located before selling.

### Orders
| Order | Placed | When triggered | Guarantees | Use |
|---|---|---|---|---|
| Market | — | Fills now | Execution | Immediacy |
| Buy limit | Below | — | Price | Buy cheaper |
| Sell limit | Above | — | Price | Take profit |
| Buy stop | Above | Market order | Neither | Protect short |
| Sell stop | Below | Market order | Neither | Protect long |
| Stop-limit | As stop | Limit order | Price, if filled | May never fill |

- **Bullish** — long stock, buy calls. **Bearish** — short stock, buy puts. A short is **covered** when the seller owns or can deliver the security; otherwise **naked**.
- **Stop trigger** — a trade at or through the stop price; executes at the next price.
- **Ex-date** — orders below the market are reduced by a cash dividend unless **DNR**.
- **Qualifiers** — **FOK**: all, immediately, or cancel; **IOC**: fill what you can now, cancel rest; **AON**: all, but can wait; **GTC**: open until filled/cancelled.
- **Solicited vs. unsolicited** — marked on the ticket. **Not-held** — time and price discretion only, good for that day; no written authority. **Discretionary** (security, action or amount) — written authorization.

### Order handling
- **Best execution (5310)** — most favorable terms reasonably available; payment for order flow (allowed if disclosed) never overrides it; no **interpositioning** a needless middleman.
- **Front-running (5270)** — trading ahead of a customer's block order. **Trading ahead of research (5280)** — also banned.
- **Manning rule (5320)** — can't trade ahead of a customer limit order at that price or better.
- **Fictitious trades or quotes (5210)** — never publish them.

## Numbers to memorize

| What | Number |
|---|---|
| Markup guideline | 5% (not a cap) |
| Round lot | 100 shares |
| NYSE hours | 9:30 am – 4:00 pm ET |
| Circuit breaker Level 1 / 2 | 7% / 13% → 15-minute halt (before 3:25 pm) |
| Circuit breaker Level 3 | 20% → closed for the day |
| Short-swing profit window | 6 months |
| Reg T | 50% |
| Order ticket retention | 3 years |

## Formulas

```
Spread = Ask − Bid
```
Quote 40.10–40.25 → spread $0.15; a market buy pays $40.25.

```
Order reduced on ex-date = Order price − Dividend (buy limits, sell stops only)
```
Sell stop at 45, $0.60 dividend → 44.40 (unless DNR).

## Exam traps

- **Trap:** A sell stop is placed above the market → **Truth:** sell stops go below to protect a long (BLiSS).
- **Trap:** A stop-limit guarantees the investor gets out → **Truth:** it becomes a limit order and may never fill on a gap down.
- **Trap:** A stop executes at the stop price → **Truth:** it becomes a market order at the next trade price.
- **Trap:** The 5% policy is a hard cap and covers new issues → **Truth:** a guideline for secondary trades only.
- **Trap:** Listed stock traded OTC is the second market → **Truth:** that's the third market.
- **Trap:** Not-held orders need written discretionary authority → **Truth:** time/price discretion needs none.
- **Trap:** A 7% drop at 3:40 pm halts trading → **Truth:** Levels 1–2 don't apply after 3:25; only 20% stops trading.
- **Trap:** An introducing firm holds customer securities → **Truth:** the clearing firm does.

## Memory hooks

- **BLiSS** — Buy Limits and Sell Stops go below; everything else (sell limits, buy stops) above.
- **"The dealer always wins the spread"** — you buy high (ask), sell low (bid).
- **"Stops start, limits lock."** A stop starts a market order; a limit locks the price.
- **"7–13–20."** Halt, halt, home.
