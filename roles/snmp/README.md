
# SNMP Role

Configures Simple Network Management Protocol (SNMP) on the switches with the follosing parameters:

Variable | Choices/Defaults | Type
--- | --- | ---
snmp.addresses|List of SNMP servers|List of Strings
snmp.rocommunity|Read-only community|String

## Example

```
snmp:
  addresses:
    - "192.168.200.11@mgmt"
    - "udp6:[::1]:161"
  rocommunity: public
```