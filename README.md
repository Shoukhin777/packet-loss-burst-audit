# Packet Loss Burst Audit

Created and owned by Shoukhin.

Analyze consecutive missing sequence positions in bounded synthetic packet observation windows.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "first": 0,
  "last": 9,
  "received": [
    0,
    1,
    4,
    5,
    6,
    9
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Inclusive first and last expected sequence numbers and unique received sequence numbers in that range. |
| Output | Expected and received counts, lost count, loss proportion, longest loss burst and inclusive missing ranges. |
| Limitations | Requires a complete expected sequence window supplied by caller. No wraparound, packet capture, duplicate accounting, actual transmission or timing inference. Missing positions are inferred only within that declared window. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#PacketLoss #NetworkMonitoring #NetworkPerformance #SequenceNumbers #Telemetry #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
