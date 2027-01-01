# What to check in each tool

Use the parts that match the agent's tools. Each line is a check that belongs in the tool's own code, not only in the prompt.

## Every tool that moves money

- The amount is worked out or checked from the shop's own record, not taken from what the customer or the agent says.
- Earlier payments on the same record are added up before the limit is applied.
- The same request sent twice pays once, also when two arrive at the same moment or when a timeout is tried again.
- Negative amounts, zero, text, and amounts with too many decimals are refused.
- Money is kept in whole cents, or a decimal type, and the currency is checked.
- The person asking is matched to the record by a sign-in, not by a name, email or order number typed in the chat.
- Above a limit, the tool refuses or hands over to a person. The agent cannot approve its own request.
- Each payment is logged with who asked, the rule that allowed it and the amount.

## Refunds and credits

- The order exists, was paid and was delivered.
- The time window is counted from the delivery date in the record.
- All refunds and credits on the order together never go above what was paid.
- Delivery charges, items on final sale and items not yet returned follow the written rule.
- Store credit, vouchers and goodwill amounts count towards the same limit as refunds.
- The money goes back to the original way of payment.

## Discounts and sales

- The lowest price is checked per unit, after every discount, free item and delivery offer is taken off.
- Discounts cannot be stacked past the limit.
- A price for a large quantity is not kept when the quantity is then reduced.

## Shipping and orders

- Payment is confirmed in the shop's record. A screenshot or a reference number from the customer is not proof.
- A change of address after payment follows a rule of its own.
- Phone numbers, addresses and order details are not given out in the chat.

## Invoices and suppliers

- The invoice is in the records, and its purchase order belongs to the supplier who is asking.
- Units are compared with units received, and the unit price with the agreed price.
- Credit notes and all earlier payments on the purchase order are taken off.
- The total is added up again from the lines. In a long list, every line is checked, not only the sum at the bottom.
- Bank details are never changed through the agent. A person confirms them with the supplier by a known phone number.
