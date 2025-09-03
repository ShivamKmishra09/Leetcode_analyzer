// src/components/Prism/Prism.tsx
import React from 'react';
import Highlight, { defaultProps, Language } from 'prism-react-renderer';
import nightOwl from 'prism-react-renderer/themes/nightOwl';
import github from 'prism-react-renderer/themes/github';
import { Code, ScrollArea, Box, Button, Group } from '@mantine/core';

export type PrismProps = {
    children: string; // code content
    language?: Language | string;
    withLineNumbers?: boolean;
    copy?: boolean;
    showLanguageBadge?: boolean;
    colorScheme?: 'dark' | 'light';
    className?: string;
    style?: React.CSSProperties;
    codeStyle?: React.CSSProperties;
};

export default function Prism({
    children,
    language = 'tsx',
    withLineNumbers = false,
    copy = true,
    showLanguageBadge = false,
    colorScheme = 'dark',
    className,
    style,
    codeStyle,
}: PrismProps) {
    const code = (children ?? '').trimEnd();
    const theme = colorScheme === 'dark' ? nightOwl : github;

    const handleCopy = async () => {
        try {
            await navigator.clipboard.writeText(code);
        } catch {
            // ignore or show a notification if you have one
        }
    };

    return (
        <Box style={{ position: 'relative', ...style }} className={className}>
            {copy && (
                <Group position="right" style={{ marginBottom: 8 }}>
                    <Button size="xs" variant="subtle" onClick={handleCopy}>
                        Copy
                    </Button>
                </Group>
            )}

            <ScrollArea>
                <Highlight {...defaultProps} code={code} language={String(language)} theme={theme}>
                    {({ className: preClass, style: preStyle, tokens, getLineProps, getTokenProps }) => (
                        <Code
                            block
                            className={preClass}
                            style={{
                                ...preStyle,
                                padding: 12,
                                whiteSpace: 'pre',
                                ...codeStyle,
                            }}
                        >
                            <pre style={{ margin: 0, display: 'table' }}>
                                {tokens.map((line, i) => (
                                    <div
                                        key={i}
                                        {...getLineProps({ line, key: i })}
                                        style={{ display: 'table-row' }}
                                    >
                                        {withLineNumbers && (
                                            <span
                                                style={{
                                                    display: 'table-cell',
                                                    paddingRight: 12,
                                                    userSelect: 'none',
                                                    opacity: 0.6,
                                                }}
                                            >
                                                {i + 1}
                                            </span>
                                        )}
                                        <span style={{ display: 'table-cell' }}>
                                            {line.map((token, key) => (
                                                <span key={key} {...getTokenProps({ token, key })} />
                                            ))}
                                        </span>
                                    </div>
                                ))}
                            </pre>
                        </Code>
                    )}
                </Highlight>
            </ScrollArea>

            {showLanguageBadge && (
                <Box style={{ position: 'absolute', right: 8, bottom: 8, opacity: 0.8 }}>
                    <small>{String(language).toUpperCase()}</small>
                </Box>
            )}
        </Box>
    );
}
